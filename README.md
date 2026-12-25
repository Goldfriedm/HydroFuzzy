# HydroFuzzy

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/drive/1TNfW3sgwiBRf29UpcOAG8GgEaXXM8Ij9?usp=sharing)
![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

**HydroFuzzy** adalah sistem kontrol manajemen air hidroponik cerdas berbasis **Logika Fuzzy** yang mengimplementasikan dua metode inferensi sekaligus — **Mamdani (Centroid Diskrit)** dan **Sugeno Orde-0 (Weighted Average)** — secara *pure Python* tanpa ketergantungan library fuzzy eksternal.

Proyek ini memetakan **4 parameter sensor lingkungan & tangki** ke **2 parameter kontrol pompa adaptif** menggunakan **81 aturan inferensi lengkap** ($3^4$), dilengkapi pengujian batch CSV, evaluasi perbandingan terhadap kontrol ambang batas kaku (*Crisp Threshold / If-Else*), validasi matematis langkah-per-langkah, ekspor CSV untuk analisis Excel, serta visualisasi grafik 2D & 3D.

---

## Fitur Utama

- **Mesin Inferensi Pure Python**: Implementasi lengkap fuzzifikasi (fungsi keanggotaan segitiga & trapesium), evaluasi 81 aturan fuzzy, inferensi **Mamdani** (implikasi MIN, agregasi MAX, defuzzifikasi Centroid diskrit), dan **Sugeno Orde-0** (Weighted Average) tanpa library eksternal.
- **Validasi Domain Input Otomatis**: Memperingatkan dan membatasi (*clamping*) nilai sensor yang keluar dari semesta pembicaraan.
- **Pengujian Manual & Batch CSV**: Mendukung input tunggal maupun pembacaan dataset CSV secara langsung tanpa `pandas`/`csv`.
- **Komparasi Crisp Threshold vs. HydroFuzzy**: Menunjukkan transisi halus (*smooth control*) dibanding lonjakan kaku pada kontrol konvensional `if-else`.
- **Validasi Matematis Rinci**: Menampilkan rincian pembilang ($\sum \alpha_i z_i$ atau $\sum y \cdot \mu(y)$) dan penyebut ($\sum \alpha_i$ atau $\sum \mu(y)$) agar mudah diverifikasi secara manual.
- **Ekspor CSV & Visualisasi Grafik**: Ekspor kurva fungsi keanggotaan, kurva agregasi, daftar 81 aturan, hasil batch, serta visualisasi kurva MF, defuzzifikasi Mamdani vs. Sugeno, *3D Control Surface*, dan grafik batang skenario.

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

---

## Struktur Direktori

```text
HydroFuzzy/
├── data/
│   └── sample_hydroponic_dataset.csv   # Contoh dataset pengujian batch (5 skenario)
├── notebooks/
│   └── HydroFuzzy_Colab.ipynb          # Notebook asli Google Colab
├── src/
│   └── hydrofuzzy/
│       ├── __init__.py                 # Ekspor API publik
│       ├── engine.py                   # Mesin Mamdani & Sugeno, MF, dan 81 aturan fuzzy
│       ├── evaluation.py               # Uji manual, batch CSV, crisp vs fuzzy, validasi matematis
│       ├── exporter.py                 # Ekspor kurva MF, agregasi, hasil batch, dan aturan ke CSV
│       └── visualization.py            # Grafik kurva MF, defuzzifikasi, 3D surface, dan komparasi
├── tests/
│   └── test_hydrofuzzy.py              # Unit test verifikasi hasil komputasi & ekspor
├── main.py                             # Entry point CLI
├── requirements.txt                    # Dependensi opsional (khusus grafik & notebook)
├── LICENSE                             # Lisensi MIT
├── .gitignore
└── README.md
```

---

## Instalasi

Mesin inti, CLI, pengujian batch CSV, validasi matematis, dan ekspor CSV **tidak memerlukan paket pihak ketiga** (cukup Python 3.10+).

Jika ingin menggunakan fitur visualisasi grafik (`--plot` / `plot`) atau menjalankan notebook lokal, instal dependensi opsional:

```bash
git clone https://github.com/<username>/HydroFuzzy.git
cd HydroFuzzy
pip install -r requirements.txt
```

---

## Cara Menjalankan

### 1. Uji Input Manual

```bash
python main.py manual --level 54.5 --water-temp 25.0 --ambient-temp 34.0 --humidity 43.5
```

Tambahkan `--plot` untuk menampilkan grafik perbandingan defuzzifikasi Mamdani vs. Sugeno, atau `--save-plot hasil.png` untuk menyimpannya ke file gambar.

### 2. Pengujian Batch dengan Dataset CSV

```bash
python main.py batch --csv data/sample_hydroponic_dataset.csv
```

Dengan ekspor hasil ke CSV:

```bash
python main.py batch --csv data/sample_hydroponic_dataset.csv --export-csv outputs/Hasil_Evaluasi_HydroFuzzy.csv
```

### 3. Perbandingan Crisp Threshold (If-Else) vs. HydroFuzzy

```bash
python main.py compare-crisp
```

### 4. Validasi Perhitungan Matematis (Pembilang & Penyebut)

```bash
python main.py validate --level 54.5 --water-temp 25.0 --ambient-temp 34.0 --humidity 43.5
```

### 5. Ekspor Data Kurva MF, Agregasi, & 81 Aturan ke CSV

```bash
python main.py export --output-dir outputs
```

### 6. Menampilkan Daftar Lengkap 81 Aturan Fuzzy

```bash
python main.py rules
```

### 7. Membuat Grafik Visualisasi (Membutuhkan `matplotlib` & `numpy`)

```bash
# Kurva seluruh Membership Function (4 input + 2 output)
python main.py plot --type mf --save-path outputs/mf_all.png --no-show

# Grafik defuzzifikasi Mamdani vs. Sugeno untuk satu kasus
python main.py plot --type defuzz --level 54.5 --water-temp 25.0 --ambient-temp 34.0 --humidity 43.5

# 3D Control Surface (Mamdani atau Sugeno)
python main.py plot --type surface --method Mamdani --ambient-temp 27.0 --humidity 65.0
```

---

## Contoh Penggunaan sebagai Modul Python

```python
import sys
sys.path.insert(0, "src")

from hydrofuzzy import inferensi_mamdani, inferensi_sugeno, bandingkan_mamdani_sugeno

res_m = inferensi_mamdani(54.5, 25.0, 34.0, 43.5)
res_s = inferensi_sugeno(54.5, 25.0, 34.0, 43.5)

print("Mamdani:", res_m["durasi_pengisian_detik"], "detik |", res_m["debit_pompa_persen"], "%")
print("Sugeno :", res_s["durasi_pengisian_detik"], "detik |", res_s["debit_pompa_persen"], "%")
```

Output:

```text
Mamdani: 40.86 detik | 73.94 %
Sugeno : 43.75 detik | 80.0 %
```

---

## Menjalankan Unit Test

```bash
python -m unittest discover -s tests -v
```

---

## Lisensi

Proyek ini dirilis di bawah lisensi [MIT](LICENSE).
