# HydroFuzzy

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1TNfW3sgwiBRf29UpcOAG8GgEaXXM8Ij9?usp=sharing)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

**HydroFuzzy** adalah sistem kontrol manajemen air hidroponik cerdas berbasis **Logika Fuzzy** yang mengimplementasikan dua model inferensi sekaligus — **Mamdani (Centroid Diskrit)** dan **Sugeno Orde-0 (Weighted Average)** — menggunakan *Python murni* tanpa library fuzzy eksternal (seperti `scikit-fuzzy`).

Repositori ini memuat:
1. **Notebook program Google Colab (`.ipynb`)**: [`notebooks/HydroFuzzy_Colab.ipynb`](notebooks/HydroFuzzy_Colab.ipynb)
2. **Panduan langkah menjalankan program**: dokumen `README.md` ini
3. **Berkas hasil perhitungan manual Bagian III.B**: [`docs/perhitungan_manual_bagian_IIIB.md`](docs/perhitungan_manual_bagian_IIIB.md)
4. **File CSV keluaran program yang dipakai pada laporan**: folder [`outputs/`](outputs/)
5. **Paket Python modular, CLI, dan unit test**: `src/hydrofuzzy/`, `main.py`, dan `tests/`

---

## Variabel Sistem

### Input (4 Parameter)

| Variabel | Rentang (Semesta) | Himpunan Fuzzy |
| :--- | :---: | :--- |
| `ketinggian_air` | `0 - 100 %` | `Rendah` (trap), `Sedang` (tri), `Tinggi` (trap) |
| `suhu_air` | `10 - 40 °C` | `Dingin` (trap), `Optimal` (tri), `Panas` (trap) |
| `suhu_lingkungan` | `15 - 45 °C` | `Sejuk` (trap), `Normal` (tri), `Panas` (trap) |
| `kelembapan_udara` | `20 - 100 % RH` | `Kering` (trap), `Ideal` (tri), `Lembap` (trap) |

### Output (2 Parameter Kontrol Adaptif)

| Variabel | Rentang | Himpunan Mamdani | Singleton Sugeno Orde-0 |
| :--- | :---: | :--- | :--- |
| `durasi_pengisian` | `0 - 60 detik` | `Tidak_Perlu`, `Singkat`, `Sedang`, `Lama` | `2.5`, `15.0`, `32.5`, `55.0` |
| `debit_pompa` | `0 - 100 %` | `Mati`, `Pelan`, `Sedang`, `Kencang` | `5.0`, `35.0`, `65.0`, `95.0` |

Basis aturan terdiri atas **81 aturan lengkap** ($3^4$) hasil kombinasi 4 variabel input dengan masing-masing 3 himpunan fuzzy.

---

## Struktur Direktori

```text
HydroFuzzy/
├── data/
│   └── sample_hydroponic_dataset.csv         # Contoh dataset pengujian batch (5 skenario)
├── docs/
│   └── perhitungan_manual_bagian_IIIB.md     # Berkas hasil perhitungan manual Bagian III.B (SK1, SK2, SK3)
├── notebooks/
│   └── HydroFuzzy_Colab.ipynb                # Notebook asli Google Colab
├── outputs/                                  # File CSV keluaran program untuk grafik & laporan
│   ├── mf_ketinggian_air.csv                 # Kurva MF input ketinggian air (201 titik)
│   ├── mf_suhu_air.csv                       # Kurva MF input suhu air (201 titik)
│   ├── mf_suhu_lingkungan.csv                # Kurva MF input suhu lingkungan (201 titik)
│   ├── mf_kelembapan_udara.csv               # Kurva MF input kelembapan udara (201 titik)
│   ├── mf_durasi_pengisian.csv               # Kurva MF output durasi pengisian (201 titik)
│   ├── mf_debit_pompa.csv                    # Kurva MF output debit pompa (201 titik)
│   ├── agregasi_kasus1_durasi_pengisian.csv  # Kurva agregasi Mamdani durasi (SK2: 54.5, 25, 34, 43.5)
│   ├── agregasi_kasus1_debit_pompa.csv       # Kurva agregasi Mamdani debit (SK2: 54.5, 25, 34, 43.5)
│   ├── hasil_batch.csv                       # Hasil ringkas pengujian batch CSV
│   ├── Hasil_Evaluasi_HydroFuzzy.csv         # Hasil lengkap pengujian batch CSV (+ kategori)
│   └── aturan_fuzzy_81.csv                   # Daftar lengkap 81 aturan inferensi
├── src/
│   └── hydrofuzzy/
│       ├── __init__.py                       # Ekspor API publik
│       ├── engine.py                         # Mesin Mamdani & Sugeno, MF, cek_domain, dan 81 aturan
│       ├── evaluation.py                     # Uji manual, batch CSV, crisp vs fuzzy, validasi matematis
│       ├── exporter.py                       # Ekspor kurva MF, agregasi, hasil batch, dan aturan ke CSV
│       └── visualization.py                  # Grafik kurva MF, defuzzifikasi, 3D surface, dan komparasi
├── tests/
│   └── test_hydrofuzzy.py                    # Unit test verifikasi hasil komputasi & ekspor
├── main.py                                   # Entry point CLI
├── requirements.txt                          # Dependensi opsional (khusus grafik & tabel pandas)
├── LICENSE                                   # Lisensi MIT
├── .gitignore
└── README.md
```

---

## Langkah Menjalankan Program

### A. Menjalankan Notebook di Google Colab (Sesuai Laporan Bagian IV.A)

1. Buka notebook [`notebooks/HydroFuzzy_Colab.ipynb`](notebooks/HydroFuzzy_Colab.ipynb) melalui tombol **Open in Colab** di atas atau unggah file `.ipynb` dari repositori ini ke Google Colab.
2. Jalankan seluruh sel secara berurutan melalui menu **`Runtime > Run all`**, karena sel **Mesin Utama HydroFuzzy** dan **`cek_domain`** harus dijalankan lebih dahulu sebelum sel pengujian lainnya.
3. **Pengujian Input Manual**: atur keempat slider (`ketinggian_air`, `suhu_air`, `suhu_lingkungan`, `kelembapan_udara`) pada bagian *1. Pengujian Input Manual*, lalu jalankan selnya untuk melihat derajat keanggotaan, aturan aktif, perbandingan Mamdani vs. Sugeno, serta grafik defuzzifikasi.
4. **Pengujian Batch dengan Dataset CSV**: unggah file CSV ke panel **Files** di sisi kiri Google Colab dan sesuaikan nama file serta nama kolom pada pemanggilan `uji_dataset_csv(...)` (secara default notebook juga otomatis membuat `sample_hydroponic_dataset.csv`).
5. **Ekspor CSV**: setelah sel ekspor dijalankan, file CSV keluaran (`mf_*.csv`, `agregasi_*.csv`, `hasil_batch.csv`, `Hasil_Evaluasi_HydroFuzzy.csv`) akan muncul di panel **Files** dan siap diunduh untuk bahan grafik/laporan.
6. **Reproduksibilitas**: program bersifat sepenuhnya **deterministik** (tidak ada proses acak sehingga *random seed* tidak diperlukan). Angka pada **Bagian III.B** dapat direproduksi persis dengan memasukkan input yang sama — misalnya input Studi Kasus 2 `(54.5, 25.0, 34.0, 43.5)` menghasilkan Durasi Pengisian **40.86 detik** dan Debit Pompa **73.94 %** pada `121` titik sampel (Sugeno: **43.75 detik** dan **80.00 %**).

---

### B. Menjalankan Secara Lokal lewat Python CLI

Mesin inti, pengujian manual, pengujian batch CSV, validasi matematis, perbandingan *crisp threshold*, dan ekspor CSV menggunakan **Pure Python** (tidak membutuhkan instalasi library eksternal, cukup Python 3.10+).

```bash
git clone https://github.com/Goldfriedm/HydroFuzzy.git
cd HydroFuzzy
```

*(Opsional)* Jika ingin menjalankan perintah visualisasi grafik (`plot` / `--plot`) atau menampilkan DataFrame di Jupyter lokal:

```bash
pip install -r requirements.txt
```

Contoh perintah CLI:

```bash
# 1. Uji input manual (contoh Studi Kasus 2 Bagian III.B)
python main.py manual --level 54.5 --water-temp 25.0 --ambient-temp 34.0 --humidity 43.5

# 2. Pengujian batch dengan dataset CSV contoh
python main.py batch --csv data/sample_hydroponic_dataset.csv

# 3. Perbandingan Crisp Threshold (If-Else) vs HydroFuzzy (Mamdani & Sugeno)
python main.py compare-crisp

# 4. Validasi matematis rinci (pembilang & penyebut)
python main.py validate --level 54.5 --water-temp 25.0 --ambient-temp 34.0 --humidity 43.5 --points 121

# 5. Ekspor ulang seluruh file CSV keluaran ke folder outputs/
python main.py export --output-dir outputs

# 6. Tampilkan daftar lengkap 81 aturan fuzzy
python main.py rules
```

---

## Verifikasi & Unit Test

Jalankan seluruh pengujian otomatis untuk memastikan kesesuaian dengan hasil perhitungan manual Bagian III.B dan notebook Colab:

```bash
python -m unittest discover -s tests -v
```

---

## Lisensi

Proyek ini dirilis di bawah lisensi [MIT](LICENSE).
