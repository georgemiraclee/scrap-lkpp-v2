# Web Scraper dengan Selenium

Berikut versi **revisi dan diperjelas** dari deskripsi “Cara Kerja Program”-mu agar lebih profesional dan mudah dipahami di README 👇

---

## ⚙️ Cara Kerja Program

1. **Membuka Halaman Awal**

   * Program menerima sebuah URL sebagai input dari pengguna.
   * Selenium secara otomatis membuka halaman web berdasarkan URL tersebut.

2. **Mengatur Tampilan Data**

   * Setelah halaman terbuka, program mengubah tampilan jumlah data per halaman menjadi **25 item** agar proses scraping lebih efisien.

3. **Mengambil Daftar Tautan**

   * Program mencari dan mengumpulkan semua tautan (link) yang sesuai dengan pola tertentu di halaman utama.
   * Setiap tautan mengarah ke halaman detail data yang akan diambil.

4. **Scraping Data dari Halaman Detail**

   * Untuk setiap tautan yang ditemukan:

     * Program membuka tautan tersebut di **tab baru** (dapat dijalankan secara batch sesuai jumlah tab yang diizinkan).
     * Mengambil informasi dari tabel atau elemen yang relevan di halaman detail.
     * Menyimpan hasilnya dalam struktur data **dictionary**, kemudian menambahkannya ke daftar data utama.
     * Menutup tab dan kembali ke halaman utama.

5. **Navigasi ke Halaman Berikutnya**

   * Jika tombol **“Next”** tersedia, program akan mengkliknya untuk berpindah ke halaman berikutnya dan mengulangi proses pengambilan data hingga seluruh halaman selesai diproses.

6. **Penyimpanan Data**

   * Setelah semua data berhasil diambil, program akan menyimpannya ke dalam folder **`data/`**.
   * File disimpan dalam dua format:

     * **CSV (`.csv`)**
     * **Excel (`.xlsx`)**
   * Jika file sudah ada, program akan memuat data lama terlebih dahulu, menambahkan data baru, lalu menyimpannya kembali agar tidak ada data yang hilang.

Berikut penjelasan yang bisa kamu tambahkan di README-mu (atau di dokumentasi internal) tentang **`config`** dan **`concurrent tabs`**, agar pembaca atau pengembang lain paham konteks teknis program scraping-mu 👇

---

## Konfigurasi (`config.json`)

Program menggunakan file konfigurasi bernama **`{filename}.json`** untuk mengatur beberapa parameter penting yang dapat disesuaikan tanpa perlu mengubah kode utama.
Beberapa parameter yang umum digunakan antara lain:

| Kunci Konfigurasi | Deskripsi                                                                                                                  |
| ----------------- | -------------------------------------------------------------------------------------------------------------------------- |
| `id`              | ID unik untuk konfigurasi scraping (bisa dikosongkan atau diisi manual).                                                   |
| `name`            | Nama konfigurasi atau label scraping (opsional).                                                                           |
| `page`            | Nomor halaman saat ini atau halaman terakhir yang telah diproses.                                                          |
| `dropdown`        | Nilai dropdown filter (misalnya tahun atau kategori) yang digunakan di halaman utama.                                      |
| `url`             | URL target utama yang akan di-scrape.                                                                                      |
| `temp_file`       | Lokasi file sementara (`.txt`) untuk menyimpan data hasil scraping sementara (stacking data sebelum disimpan ke CSV/XLSX). |
| `storingdatafile` | Lokasi file akhir (`.csv`) tempat hasil scraping lengkap akan disimpan.                                                    |


File contoh:

```json
{
  "id": "",
  "name": "",
  "page": 1,
  "dropdown": "Tahun 2015",
  "url": "https://spse.inaproc.id/pu/lelang?kategoriId=&tahun=2015",
  "temp_file": "config/scraping_spse_inaproc_id_pu_lelang_kategoriId_tahun_2015.txt",
  "storingdatafile": "data/scraping_spse_inaproc_id_pu_lelang_kategoriId_tahun_2015.csv"
}
```

---

## Concurrent Tabs

Untuk mempercepat proses scraping, program menggunakan mekanisme **multi-tab concurrency**:
daripada memproses setiap tautan satu per satu, program membuka beberapa tab sekaligus, membiarkan semuanya **memuat halaman secara paralel**, lalu melakukan scraping setelah semua halaman siap.

### Langkah Kerja:

1. **Ambil batch tautan**

   * Program mengambil sejumlah tautan dari daftar `targetLinks` sesuai nilai `concurrent_tabs`.
     Contoh: jika `concurrent_tabs = 3`, maka 3 tautan pertama akan diproses bersamaan.

2. **Buka semua tab terlebih dahulu**

   * Program membuka setiap tautan di tab baru menggunakan Selenium (`driver.execute_script("window.open(...)")`).
   * Tab-tab ini akan memuat halaman masing-masing **secara bersamaan** di background.

3. **Tunggu halaman selesai dimuat**

   * Setelah semua tab terbuka, program akan menunggu beberapa detik (`wait_time`) untuk memastikan seluruh halaman benar-benar siap di-scrape (tidak error atau belum selesai render).

4. **Scrape data secara berurutan**

   * Setelah semua tab terload, program mulai melakukan **pengambilan data** (`scrapData`) dari masing-masing tab satu per satu.
   * Dengan cara ini, program menghindari masalah seperti data belum muncul karena halaman belum selesai dimuat.

5. **Tutup tab dan kembali ke tab utama**

   * Setelah selesai mengambil data dari suatu tab, program menutup tab tersebut dan kembali fokus ke tab utama sebelum melanjutkan batch berikutnya.

6. **Ulangi proses untuk batch berikutnya**

   * Setelah batch pertama selesai, program mengambil batch tautan berikutnya dan mengulang langkah di atas hingga semua tautan selesai diproses.

## How to Run

### Create Virtual Environment
#### Create `.venv` in Windows
```sh
python -m venv .venv
```

#### Create `.venv` in Linux
```sh
python3 -m venv .venv
```

### Activate Virtual Environment
#### Windows `(git bash)`:
```sh
source .venv\Scripts\activate
```
#### Linux/Mac:
```sh
source .venv/bin/activate
```

### Install Dependencies
```sh
pip install -r requirements.txt
```

### Run the Program
#### Manual Execution [Recomended]:
```sh
python run.py
```

#### Running with Shell Script (`full_scrap.sh`) [as the starting scrapping project]:
```sh
#!/bin/bash

# Berhenti jika ada error
set -e

# Array of URLs
url_targets=(
    "https://spse.inaproc.id/pu/lelang?kategoriId=&tahun=2015"
    "https://spse.inaproc.id/pu/lelang?kategoriId=&tahun=2016"
    "https://spse.inaproc.id/pu/lelang?kategoriId=&tahun=2017"
    "https://spse.inaproc.id/pu/lelang?kategoriId=&tahun=2018"
    "https://spse.inaproc.id/pu/lelang?kategoriId=&tahun=2019"
    "https://spse.inaproc.id/pu/lelang?kategoriId=&tahun=2020"
    "https://spse.inaproc.id/pu/lelang?kategoriId=&tahun=2021"
    "https://spse.inaproc.id/pu/lelang?kategoriId=&tahun=2022"
    "https://spse.inaproc.id/pu/lelang?kategoriId=&tahun=2023"
    "https://spse.inaproc.id/pu/lelang?kategoriId=&tahun=2024"
)

for url in "${url_targets[@]}"; do
    echo "Scraping data from: $url"
    python main.py -url="$url"
done

echo "All URLs processed!"

```

#### Run the Script 
```sh
chmod +x run.sh
./run.sh
```

