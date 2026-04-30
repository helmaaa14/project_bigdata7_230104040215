# Praktikum 3 - Batch Data Analytics + Visualization Layer
**Nama:** Helma Afifah  
**NIM:** 230104040215  
**Mata Kuliah:** Big Data Technology  
**Dosen:** Muhayat, M.IT  
**Tahun:** 2026

---

## Deskripsi Project
Pipeline Big Data end-to-end dari raw CSV sampai dashboard Power BI
menggunakan PySpark sebagai distributed processing engine.

## Arsitektur Pipeline
```
Raw CSV → Spark Processing → Clean Parquet → Analytics Layer → Serving CSV → Power BI
```

---

## Setup Laptop (Spesifikasi Environment)

### OS & Environment
- Windows 11 + WSL2 (Ubuntu 22.04)
- VS Code dengan extension Remote WSL
- Python 3.12
- Java JDK 17 (untuk PySpark)

### Library Python yang Terinstall
| Library | Versi | Kegunaan |
|---|---|---|
| pyspark | 3.x | Distributed data processing |
| pandas | 2.x | Data manipulation |
| matplotlib | 3.x | Visualisasi grafik |

### Tools BI
- Power BI Desktop (Windows)

### Cara Install Ulang Library (jika perlu)
```bash
# Masuk ke folder project
cd /mnt/c/Users/ACER/Documents/project_bigdata_230104040215

# Aktifkan virtual environment
source venv/bin/activate

# Install semua library sekaligus
pip install pyspark pandas matplotlib
```

---

## Struktur Folder Project
```
project_bigdata_230104040215/
├── data/
│   ├── raw/
│   │   └── ecommerce_orders.csv
│   ├── clean/
│   │   └── parquet/
│   └── serving/
│       ├── total_revenue_final.csv
│       ├── top_products_final.csv
│       ├── category_revenue_final.csv
│       ├── total_revenue/
│       ├── top_products/
│       ├── category_revenue/
│       └── avg_transaction/
├── scripts/
│   ├── processing_layer.py
│   ├── analytics_layer.py
│   └── visualization_layer.py
├── reports/
│   ├── category_revenue.png
│   └── top_products.png
├── .gitignore
└── README.md
```

---

## Cara Menjalankan Project

### 1. Aktifkan Environment
```bash
cd /mnt/c/Users/ACER/Documents/project_bigdata_230104040215
source venv/bin/activate
```

### 2. Generate Dataset
```bash
python3 data/raw/generate_data.py
```

### 3. Processing Layer (Spark)
```bash
python3 scripts/processing_layer.py
```

### 4. Analytics Layer (KPI)
```bash
python3 scripts/analytics_layer.py
```

### 5. Visualization Layer (Grafik)
```bash
python3 scripts/visualization_layer.py
```

### 6. Lihat Hasil Grafik
```bash
explorer.exe reports
```

---

## Hasil KPI Dashboard
| KPI | Nilai |
|---|---|
| Total Revenue | Rp 110,040,256,900 |
| Top Product | Speaker (419 unit) |
| Kategori Tertinggi | Accessories |
| Total Records Bersih | 753 transaksi |

---

## Catatan untuk Praktikum Berikutnya
- Virtual environment ada di folder `venv/` — selalu aktifkan dulu dengan `source venv/bin/activate`
- Java sudah terinstall di WSL — tidak perlu install ulang
- PySpark butuh Java, pastikan Java aktif dengan `java -version`
- Dataset bisa digenerate ulang dengan `python3 data/raw/generate_data.py`
- File Power BI tersimpan di `bigdata_dashboard.pbix` (tidak diupload ke GitHub karena ukuran besar)
```
**Ctrl+X** → **Y** → **Enter**

---

### Step 4 — Buat Repository di GitHub

1. Buka **github.com** di browser
2. Login dengan akun **Helmaaa14**
3. Klik **"+"** pojok kanan atas → **"New repository"**
4. Isi seperti ini:
   - Repository name: `projectbigdata3_230104040215`
   - Description: `Praktikum 3 Big Data - Batch Analytics & Visualization - Helma Afifah 230104040215`
   - Pilih: **Public**
   - **JANGAN** centang apapun di bagian Initialize
5. Klik **"Create repository"**
6. **Copy URL** yang muncul — bentuknya:
```
https://github.com/Helmaaa14/projectbigdata3_230104040215.git
