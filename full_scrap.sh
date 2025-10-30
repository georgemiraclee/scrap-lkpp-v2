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
