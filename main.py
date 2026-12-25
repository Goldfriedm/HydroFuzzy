"""Antarmuka baris perintah (CLI) untuk menjalankan sistem HydroFuzzy."""

from __future__ import annotations

import argparse
import os
import sys

# Pastikan paket di dalam folder src/ dapat diimpor langsung tanpa instalasi editable
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(ROOT_DIR, "src")
if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from hydrofuzzy import (  # noqa: E402
    ATURAN_FUZZY,
    ekspor_agregasi_csv,
    ekspor_aturan_csv,
    ekspor_hasil_batch_csv,
    ekspor_hasil_ke_csv,
    ekspor_mf_csv,
    jalankan_uji_manual,
    uji_dataset_csv,
    uji_perbandingan_crisp_vs_fuzzy,
    validasi_matematis,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hydrofuzzy",
        description=(
            "HydroFuzzy: Sistem Kontrol Manajemen Air Hidroponik Cerdas "
            "Berbasis Logika Fuzzy (Mamdani & Sugeno Orde-0)."
        ),
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # 1. Uji Manual
    p_manual = sub.add_parser("manual", help="Jalankan inferensi untuk satu set input manual.")
    p_manual.add_argument("--level", type=float, default=54.5, help="Ketinggian air (0-100 %%)")
    p_manual.add_argument("--water-temp", type=float, default=25.0, help="Suhu air (10-40 °C)")
    p_manual.add_argument(
        "--ambient-temp", type=float, default=34.0, help="Suhu lingkungan (15-45 °C)"
    )
    p_manual.add_argument(
        "--humidity", type=float, default=43.5, help="Kelembapan udara (20-100 %% RH)"
    )
    p_manual.add_argument("--plot", action="store_true", help="Tampilkan grafik defuzzifikasi.")
    p_manual.add_argument("--save-plot", type=str, default=None, help="Simpan grafik ke file PNG.")

    # 2. Uji Batch CSV
    p_batch = sub.add_parser("batch", help="Jalankan inferensi batch pada file dataset CSV.")
    p_batch.add_argument(
        "--csv",
        type=str,
        default=os.path.join(ROOT_DIR, "data", "sample_hydroponic_dataset.csv"),
        help="Path ke file dataset CSV.",
    )
    p_batch.add_argument("--col-level", type=str, default="water_level_pct")
    p_batch.add_argument("--col-water-temp", type=str, default="water_temp_c")
    p_batch.add_argument("--col-ambient-temp", type=str, default="ambient_temp_c")
    p_batch.add_argument("--col-humidity", type=str, default="ambient_humidity_pct")
    p_batch.add_argument("--max-rows", type=int, default=20)
    p_batch.add_argument("--export-csv", type=str, default=None, help="Ekspor hasil lengkap ke CSV.")
    p_batch.add_argument(
        "--export-summary", type=str, default=None, help="Ekspor hasil ringkas ke CSV."
    )
    p_batch.add_argument("--plot", action="store_true", help="Tampilkan grafik perbandingan batch.")
    p_batch.add_argument("--save-plot", type=str, default=None, help="Simpan grafik batch ke PNG.")

    # 3. Perbandingan Crisp vs Fuzzy
    sub.add_parser(
        "compare-crisp",
        help="Bandingkan kontrol ambang batas kaku (Crisp If-Else) dengan Mamdani & Sugeno.",
    )

    # 4. Validasi Matematis
    p_val = sub.add_parser(
        "validate", help="Cetak rincian matematis pembilang & penyebut (Mamdani & Sugeno)."
    )
    p_val.add_argument("--level", type=float, default=54.5)
    p_val.add_argument("--water-temp", type=float, default=25.0)
    p_val.add_argument("--ambient-temp", type=float, default=34.0)
    p_val.add_argument("--humidity", type=float, default=43.5)
    p_val.add_argument("--points", type=int, default=121, help="Jumlah titik sampel Mamdani.")

    # 5. Ekspor CSV
    p_exp = sub.add_parser(
        "export",
        help="Ekspor seluruh kurva MF, agregasi kasus uji, dan daftar 81 aturan ke CSV.",
    )
    p_exp.add_argument(
        "--output-dir",
        type=str,
        default=os.path.join(ROOT_DIR, "outputs"),
        help="Direktori tujuan penyimpanan CSV.",
    )
    p_exp.add_argument("--level", type=float, default=54.5)
    p_exp.add_argument("--water-temp", type=float, default=25.0)
    p_exp.add_argument("--ambient-temp", type=float, default=34.0)
    p_exp.add_argument("--humidity", type=float, default=43.5)
    p_exp.add_argument("--case-name", type=str, default="kasus1")

    # 6. Tampilkan 81 Aturan
    sub.add_parser("rules", help="Tampilkan seluruh 81 basis aturan fuzzy HydroFuzzy.")

    # 7. Plot Visualisasi
    p_plot = sub.add_parser("plot", help="Buat grafik visualisasi (butuh matplotlib & numpy).")
    p_plot.add_argument(
        "--type",
        choices=["mf", "defuzz", "surface"],
        default="mf",
        help="Jenis grafik yang ingin dibuat.",
    )
    p_plot.add_argument("--method", choices=["Mamdani", "Sugeno"], default="Mamdani")
    p_plot.add_argument("--level", type=float, default=54.5)
    p_plot.add_argument("--water-temp", type=float, default=25.0)
    p_plot.add_argument("--ambient-temp", type=float, default=27.0)
    p_plot.add_argument("--humidity", type=float, default=65.0)
    p_plot.add_argument("--save-path", type=str, default=None, help="Simpan grafik ke file PNG.")
    p_plot.add_argument("--no-show", action="store_true", help="Jangan membuka jendela grafik.")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "manual":
        jalankan_uji_manual(
            args.level,
            args.water_temp,
            args.ambient_temp,
            args.humidity,
            show_plot=args.plot,
            save_plot_path=args.save_plot,
        )
        return 0

    if args.command == "batch":
        hasil = uji_dataset_csv(
            args.csv,
            kolom_level=args.col_level,
            kolom_suhu_air=args.col_water_temp,
            kolom_suhu_ling=args.col_ambient_temp,
            kolom_lembap=args.col_humidity,
            maks_tampil=args.max_rows,
        )
        if args.export_csv:
            ekspor_hasil_ke_csv(hasil, args.export_csv)
        if args.export_summary:
            ekspor_hasil_batch_csv(hasil, args.export_summary)
        if args.plot or args.save_plot:
            from hydrofuzzy.visualization import plot_grafik_komparasi_skenario

            skenario = [
                (
                    item["input"].get("timestamp", f"Baris {item['baris']}")[-8:-3]
                    if "timestamp" in item["input"]
                    else f"Baris {item['baris']}",
                    float(item["input"][args.col_level]),
                    float(item["input"][args.col_water_temp]),
                    float(item["input"][args.col_ambient_temp]),
                    float(item["input"][args.col_humidity]),
                )
                for item in hasil
            ]
            plot_grafik_komparasi_skenario(
                skenario, show=args.plot, save_path=args.save_plot
            )
        return 0

    if args.command == "compare-crisp":
        uji_perbandingan_crisp_vs_fuzzy()
        return 0

    if args.command == "validate":
        validasi_matematis(
            args.level,
            args.water_temp,
            args.ambient_temp,
            args.humidity,
            jumlah_titik=args.points,
        )
        return 0

    if args.command == "export":
        ekspor_mf_csv(output_dir=args.output_dir)
        ekspor_agregasi_csv(
            args.level,
            args.water_temp,
            args.ambient_temp,
            args.humidity,
            nama_kasus=args.case_name,
            output_dir=args.output_dir,
        )
        ekspor_aturan_csv(os.path.join(args.output_dir, "aturan_fuzzy_81.csv"))
        return 0

    if args.command == "rules":
        print(
            f"{'No':<3} | {'Ketinggian':<10} | {'Suhu Air':<8} | {'Suhu Ling':<9} | "
            f"{'Kelembapan':<10} || {'Durasi':<11} | {'Debit':<8}"
        )
        print("-" * 76)
        for idx, rule in enumerate(ATURAN_FUZZY, start=1):
            c = rule["if"]
            t = rule["then"]
            print(
                f"{idx:<3} | {c['ketinggian_air']:<10} | {c['suhu_air']:<8} | "
                f"{c['suhu_lingkungan']:<9} | {c['kelembapan_udara']:<10} || "
                f"{t['durasi_pengisian']:<11} | {t['debit_pompa']:<8}"
            )
        return 0

    if args.command == "plot":
        from hydrofuzzy.visualization import (
            plot_defuzzifikasi_perbandingan,
            plot_semua_mf,
            plot_surface_3d,
        )

        show = not args.no_show
        if args.type == "mf":
            plot_semua_mf(show=show, save_path=args.save_path)
        elif args.type == "defuzz":
            plot_defuzzifikasi_perbandingan(
                args.level,
                args.water_temp,
                args.ambient_temp,
                args.humidity,
                show=show,
                save_path=args.save_path,
            )
        elif args.type == "surface":
            plot_surface_3d(
                metode=args.method,
                suhu_lingkungan=args.ambient_temp,
                kelembapan_udara=args.humidity,
                show=show,
                save_path=args.save_path,
            )
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
