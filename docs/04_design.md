# Design: KuliahTodo

## Commands

| Command | What it does | Example | Use Case |
|---------|--------------|---------|----------|
| `add <mata_kuliah> <YYYY-MM-DD> <HH:MM> <judul>` | Tambah tugas baru | `add PBO 2026-12-15 23:59 Tugas 1` | UC1 |
| `list` | Tampilkan semua tugas, urut dari tenggat terdekat | `list` | UC2 |
| `done <judul>` | Tandai tugas selesai | `done Tugas 1` | UC3 |
| `delete <judul>` | Hapus tugas | `delete Tugas 1` | UC4 |
| `upcoming` | Tampilkan tugas belum selesai dengan tenggat dalam 7 hari ke depan | `upcoming` | UC5 |
| `exit` | Tutup app | `exit` | - |

Catatan format:
- Nama mata kuliah ditulis satu kata (misalnya `PBO`, `Kalkulus`).
- Judul adalah semua teks setelah jam, jadi boleh mengandung spasi.
- Judul tidak boleh kembar. Huruf besar/kecil dibedakan, jadi `tugas1` dan `Tugas1` dianggap berbeda.

## Data Storage

Data disimpan dalam file JSON `tasks.json`. File disimpan otomatis setiap kali tugas ditambah, ditandai selesai, atau dihapus, dan dimuat saat app dibuka (R6).

```json
[
  {"title": "Tugas 1", "course": "PBO", "due": "2026-12-15 23:59", "done": false},
  {"title": "Laporan Praktikum", "course": "Fisika", "due": "2026-12-18 08:00", "done": true}
]
```

| Field | Tipe | Keterangan |
|-------|------|------------|
| `title` | string | Judul tugas, unik, tidak boleh kosong |
| `course` | string | Nama mata kuliah, tidak boleh kosong |
| `due` | string | Tenggat dengan format `YYYY-MM-DD HH:MM` |
| `done` | boolean | `false` saat tugas dibuat, `true` setelah `done` |

Nomor tugas di `list` tidak disimpan, hanya dihitung dari urutan tampilan.

## Code Structure

Bahasa: Python 3.10+, hanya library bawaan (`json`, `datetime`).

| Function | Job | Req |
|----------|-----|-----|
| `load_tasks()` | Baca `tasks.json` saat app dibuka. File belum ada: daftar kosong. File rusak: tampilkan peringatan, daftar kosong | R6 |
| `save_tasks()` | Tulis daftar tugas ke `tasks.json` | R6 |
| `parse_due()` | Periksa tanggal dan jam lewat parse_text(), ubah jadi waktu tenggat. Salah format: tampilkan pesan error, tidak ada hasil (None) | R1 |
| `add_task()` | Periksa input, cek judul belum dipakai, tambah tugas, simpan | R1, R6 |
| `list_tasks()` | Tampilkan semua tugas lewat show_tasks(), urut dari tenggat terdekat. Belum ada tugas: tampilkan pesan | R2 |
| `mark_done()` | Cari tugas dengan judul sama persis, tandai selesai, simpan | R3, R6 |
| `delete_task()` | Cari tugas dengan judul sama persis, hapus, simpan | R4, R6 |
| `upcoming_tasks()` | Pilih tugas belum selesai dengan tenggat dari sekarang sampai 7 hari ke depan, tampilkan lewat show_tasks() | R5 |
| `main()` | Jalankan loop perintah, baca input, panggil function yang sesuai | - |
| `parse_text()` | Helper parse_due(): ubah teks menjadi waktu, menolak format yang tidak persis (misalnya 2026-2-3). Salah format: tidak ada hasil (None), tanpa mencetak pesan | R1 |
| `get_due()` | Helper: ubah teks tenggat sebuah tugas menjadi waktu, dipakai untuk mengurutkan dan membandingkan | R2, R5 |
| `find_task()` | Helper: cari tugas dengan judul sama persis. Judul kosong atau tidak ditemukan: tampilkan pesan error, tidak ada hasil (None). berfungsi untuk mark_done() dan delete_task() | R3, R4 |
| `format_task()` | Helper: ubah satu tugas menjadi satu baris teks (nomor, judul, mata kuliah, tenggat, status) | R2, R5 |
| `show_tasks()` | Helper: urutkan tugas dari tenggat terdekat, lalu tampilkan satu baris per tugas | R2, R5 |
| `run_command()` | Helper main(): jalankan satu perintah dan panggil function yang sesuai. Perintah tidak dikenal: tampilkan pesan. Return False jika app harus berhenti | - |
