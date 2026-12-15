# taskly-
Pemrograman Dasar Kelompok 9 

Deskripsi Proyek

Taskly adalah aplikasi pengelola dan pengingat tugas berbasis GUI yang dikembangkan menggunakan bahasa pemrograman Python, library PySide6, dan Qt Designer. Aplikasi ini membantu pengguna mencatat tugas beserta tenggat waktunya, memantau tugas mana yang harus dikerjakan lebih dulu, dan memberi peringatan ketika deadline mendekat maupun sudah terlewat padahal tugas belum selesai.

Setiap tugas menyimpan nama tugas, mata pelajaran/mata kuliah, detail, tanggal deadline, dan status pengerjaan. Data disimpan dalam file JSON (`tugas.json`) sehingga tidak hilang ketika aplikasi ditutup.

Proyek ini merupakan Project Ujian Akhir Semester mata kuliah Pemrograman Dasar, Program Studi S1 Sains Data, Universitas Negeri Surabaya.

Latar Belakang

Selama berkuliah, mahasiswa tidak lepas dari kewajiban mengerjakan tugas-tugas studi. Banyaknya tugas dan kegiatan menuntut kemampuan mengatur waktu yang baik. Kenyataannya, tidak semua mahasiswa mampu melakukannya. Menurut Djamarah (2002), banyak pelajar dan mahasiswa mengeluh karena tidak bisa membagi waktu dengan baik, sehingga muncul kebiasaan menunda mengerjakan tugas.

Salah satu cara membantu mahasiswa mengelola waktu adalah dengan alat bantu yang mencatat tugas beserta tenggatnya dan mengingatkan sebelum waktunya habis. Berdasarkan kebutuhan tersebut, dirancang aplikasi sederhana bernama Taskly. Pembuatan aplikasi ini sekaligus menjadi sarana menerapkan konsep dasar pemrograman, yaitu _class_, fungsi, percabangan, perulangan, dan pengolahan file.

Tujuan Proyek

1. Mengembangkan aplikasi sederhana yang dapat membantu mahasiswa mencatat dan mengelola tugas akademik.
2. Memudahkan pengguna mengetahui tenggat waktu setiap tugas agar tidak terlambat mengumpulkannya.
3. Menyediakan fitur pengingat untuk tugas yang mendekati deadline maupun yang telah melewati batas pengumpulan.
4. Menerapkan konsep dasar pemrograman Python melalui pembuatan aplikasi berbasis GUI.
5. Mengimplementasikan penggunaan Qt Designer dan library PySide6 dalam pengembangan antarmuka aplikasi.

Fitur Program

| Fitur | Keterangan |
|---|---|
| Tambah tugas | Input nama tugas, mata pelajaran, detail, tanggal deadline (pemilih tanggal), dan status. |
| Validasi data | Nama tugas dan mata pelajaran wajib diisi; peringatan muncul jika belum lengkap. |
| Daftar tugas | Tabel berisi nomor, status, nama tugas, mata pelajaran, deadline, dan keterangan sisa waktu (mis. "Besok", "8 hari lagi", "Terlambat 2 hari"). |
| Ubah tugas | Pilih tugas di tabel, data tampil di formulir, lalu simpan perubahan. |
| Ubah status | Tombol untuk berpindah status antara _Belum Selesai_ dan _Selesai_. |
| Hapus tugas | Dilengkapi dialog konfirmasi untuk mencegah penghapusan tidak sengaja. |
| Pengurutan otomatis | Tugas belum selesai tampil lebih dulu berdasarkan deadline terdekat; tugas selesai di bagian bawah. |
| Pengingat deadline | Pop-up peringatan untuk tugas dengan deadline ≤ 3 hari dan untuk tugas yang terlewat tetapi belum selesai. Banner status juga tampil di halaman utama. |
| Pemeriksaan berkala | Deadline dicek otomatis setiap 1 menit selama aplikasi berjalan. |
| Penanda warna | Merah (terlewat), oranye (mendekati deadline), hijau (selesai), putih (normal). |
| Statistik tugas | Total tugas, belum selesai, selesai, dan deadline mendesak, diperbarui otomatis. |
| Penyimpanan JSON | Data tersimpan di `tugas.json`, dimuat ulang saat aplikasi dibuka. Penyimpanan memakai file sementara agar aman, dan file JSON yang rusak ditangani dengan pesan peringatan. |

Teknologi yang Digunakan

Bahasa & perangkat lunak
- Python
- Qt Designer (perancangan antarmuka visual)
- Visual Studio Code

Library
- PySide6 — antarmuka GUI (`QApplication`, `QWidget`, `QTableWidget`, `QMessageBox`, `QTimer`, `QDate`, `QBrush`, `QColor`, dll.)
- Modul bawaan Python: `json`, `os`, `sys`, `uuid`, `datetime`

Struktur Repositori

```
taskly/
├── taskly.py          # Program utama (logika aplikasi, class Taskly)
├── ui_taskly.py       # Antarmuka hasil konversi dari Qt Designer
├── taskly.ui          # File rancangan Qt Designer
├── tugas.json         # Penyimpanan data tugas (dibuat otomatis)
├── docs/              # Dokumentasi (laporan & tangkapan layar)
│   └── Laporan_Hasil_Project_UAS_Taskly_PEMDAS_26E_Kelompok_9.pdf
└── README.md
```

Persyaratan Instalasi

- Python 3.9 atau lebih baru
- pip (pengelola paket Python)
- Library PySide6

Instal dependensi dengan:

```bash
pip install PySide6
```

Cara Menjalankan Program

1. Clone repositori
   ```bash
   git clone https://github.com/<username>/taskly.git
   cd taskly
   ```
2. (Opsional) Buat virtual environment
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```
3. Instal PySide6
   ```bash
   pip install PySide6
   ```
4. (Hanya jika `ui_taskly.py` belum ada) konversi file rancangan Qt Designer:
   ```bash
   pyside6-uic taskly.ui -o ui_taskly.py
   ```
5. Jalankan aplikasi
   ```bash
   python taskly.py
   ```

File `tugas.json` akan dibuat otomatis di folder yang sama setelah tugas pertama disimpan.

Cara Penggunaan Singkat

- Menambah tugas: isi formulir di sisi kiri → klik + Tambah Tugas.
- Mengubah tugas: klik baris di tabel → ubah data di formulir → klik Simpan Perubahan.
- Mengubah status: pilih tugas → klik Tandai Selesai / Belum.
- Menghapus tugas: pilih tugas → klik Hapus Tugas → konfirmasi Yes.
- Mengosongkan formulir: klik Kosongkan Form.

Dokumentasi Program

Dokumentasi lengkap tersedia dalam laporan proyek (`docs/`). Berikut tangkapan layar aplikasi; letakkan gambar pada folder `docs/images/`.

| Tampilan | Gambar |
|---|---|
| Tampilan utama | `![Tampilan Utama](docs/images/tampilan-utama.png)` |
| Pengisian tugas | `![Pengisian Tugas](docs/images/pengisian-tugas.png)` |
| Daftar tugas (dengan penanda warna) | `![Daftar Tugas](docs/images/daftar-tugas.png)` |
| Notifikasi deadline | `![Notifikasi Deadline](docs/images/notifikasi-deadline.png)` |
| Statistik tugas | `![Statistik Tugas](docs/images/statistik-tugas.png)` |

Alur Kerja Singkat

1. Aplikasi dijalankan dan memuat data dari `tugas.json`.
2. Halaman utama dan daftar tugas ditampilkan, lalu deadline diperiksa.
3. Jika ada tugas yang perlu diingatkan, pop-up dan banner peringatan tampil.
4. Pengguna menambah, mengubah, mengubah status, atau menghapus tugas.
5. Setiap perubahan diperbarui di tabel dan statistik, lalu disimpan ke JSON.
6. Pemeriksaan deadline berulang setiap 1 menit.

Format Data (`tugas.json`)

```json
[
    {
        "id": "a1b2c3d4e5f6...",
        "nama": "Makalah",
        "mapel": "Agama",
        "detail": "Pertemuan 14-15",
        "deadline": "2026-12-15",
        "selesai": false
    }
]
```

Identitas Pengembang

Kelompok 9 — PEMDAS 26E

| No | Nama | NIM |
|---|---|---|
| 1 | Adinda Nayla | 26031554021 |
| 2 | Annisa Kayla Yasmin | 26031554027 |
| 3 | M. Farel Maulana | 26031554173 |

Dosen Pengampu: Siska Puspitaningsih, S.Kom., M.Kom.

Program Studi: S1 Sains Data
Fakultas: Matematika dan Ilmu Pengetahuan Alam
Universitas: Universitas Negeri Surabaya (2026/2027)
