# FTTH ODP & ODC Spatial Mapper

Toolkit pemetaan spasial dan konversi data infrastruktur jaringan **Fiber To The Home (FTTH)** untuk memvisualisasikan sebaran titik **Optical Distribution Cabinet (ODC)** dan **Optical Distribution Point (ODP)** beserta kapasitas *core/port* yang tersedia.

> **Catatan Keamanan Data:** Seluruh titik koordinat dan kode perangkat yang disertakan di dalam repository ini merupakan **data sampel (*dummy*)** di koridor Cepu–Bojonegoro untuk keperluan dokumentasi teknis, pembelajaran sistem informasi geografis (GIS), dan portofolio jaringan.

---

## Fitur Utama

* **Konversi Data Otomatis:** Mengubah dataset tabular (`.csv`) hasil ekspor manajemen jaringan menjadi format spasial standar (`.geojson`) menggunakan Python.
* **Native GitHub Map Preview:** File `.geojson` otomatis dirender menjadi peta interaktif langsung di halaman repository GitHub tanpa memerlukan aplikasi tambahan.
* **WebGIS Ringan (Leaflet.js):** Antarmuka peta berbasis web (`index.html`) yang responsif di perangkat *mobile* maupun *desktop* untuk memfilter titik berdasarkan kode wilayah dan sisa kapasitas *port*.
* **Tracking Kapasitas Core:** Menampilkan informasi total kapasitas *splitter*, jumlah *core* terpakai, serta sisa *port* kosong pada setiap titik distribusi.

---

## Struktur Direktori

```text
ftth-odp-spatial-mapper/
├── data/
│   ├── odp_sample.csv          # Dataset sampel koordinat & kapasitas port ODP/ODC
│   └── odp_sample.geojson      # Output spasial untuk preview peta GitHub & Leaflet
├── scripts/
│   └── csv_to_geojson.py       # Script konversi CSV ke GeoJSON
├── index.html                  # Halaman WebGIS interaktif berbasis Leaflet.js
└── README.md                   # Dokumentasi proyek
