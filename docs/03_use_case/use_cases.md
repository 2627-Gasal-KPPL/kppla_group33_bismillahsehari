# Use Cases: KuliahTodo

![Use case diagram](use_case_diagram.png)

## UC1: Add Task
- **Actor:** User
- **Requirement:** R1, R6
- **Main steps:**
  1. User mengetik `add <mata_kuliah> <YYYY-MM-DD> <HH:MM> <judul>`
  2. App memeriksa mata kuliah, tanggal, jam, dan judul
  3. App memeriksa bahwa judul belum dipakai tugas lain (huruf besar/kecil dibedakan, jadi "tugas1" dan "Tugas1" dianggap berbeda)
  4. App menyimpan tugas baru ke file
  5. App menampilkan "Tugas ditambahkan: <judul> (<mata_kuliah>, <tanggal> <jam>)"
- **Wrong input:**
  - Argumen kurang: app menampilkan "Format salah. Gunakan: add <mata_kuliah> <YYYY-MM-DD> <HH:MM> <judul>"
  - Mata kuliah kosong: app menampilkan "Mata kuliah tidak boleh kosong"
  - Judul kosong: app menampilkan "Judul tidak boleh kosong"
  - Judul sudah ada (persis sama, termasuk huruf besar/kecil): app menampilkan "Tugas dengan judul '<judul>' sudah ada"
  - Format atau nilai tanggal salah (misalnya `2026-02-30`): app menampilkan "Format tanggal harus YYYY-MM-DD"
  - Format atau nilai jam salah (misalnya `25:70`): app menampilkan "Format jam harus HH:MM (00:00 - 23:59)"

## UC2: List Tasks
- **Actor:** User
- **Requirement:** R2
- **Main steps:**
  1. User mengetik `list`
  2. App mengurutkan semua tugas dari tenggat (tanggal dan jam) terdekat
  3. App menampilkan satu baris per tugas: nomor, judul tugas, mata kuliah, tanggal dan jam, dan status (belum/selesai)
- **Wrong input:**
  - Belum ada tugas: app menampilkan "Belum ada tugas"

## UC3: Mark Task as Done
- **Actor:** User
- **Requirement:** R3, R6
- **Main steps:**
  1. User mengetik `done <judul>`
  2. App mencari tugas dengan judul yang sama persis (huruf besar/kecil dibedakan)
  3. App menandai tugas selesai dan menyimpan ke file
  4. App menampilkan "Tugas '<judul>' selesai"
- **Wrong input:**
  - Judul tidak ditemukan: app menampilkan "Tugas tidak ditemukan"
  - Judul kosong: app menampilkan "Judul tidak boleh kosong"

## UC4: Delete Task
- **Actor:** User
- **Requirement:** R4, R6
- **Main steps:**
  1. User mengetik `delete <judul>`
  2. App mencari tugas dengan judul yang sama persis (huruf besar/kecil dibedakan)
  3. App menghapus tugas dan menyimpan ke file
  4. App menampilkan "Tugas '<judul>' dihapus"
- **Wrong input:**
  - Judul tidak ditemukan: app menampilkan "Tugas tidak ditemukan"
  - Judul kosong: app menampilkan "Judul tidak boleh kosong"

## UC5: View Upcoming Tasks
- **Actor:** User
- **Requirement:** R5
- **Main steps:**
  1. User mengetik `upcoming`
  2. App mengambil waktu sekarang
  3. App memilih tugas yang belum selesai dengan tenggat dari sekarang sampai 7 hari ke depan (tugas yang tenggatnya sudah lewat tidak ikut)
  4. App menampilkan tugas tersebut, urut dari tenggat terdekat
- **Wrong input:**
  - Tidak ada tugas yang cocok: app menampilkan "Tidak ada tugas dalam 7 hari ke depan"

## UC6: Load Saved Tasks
- **Actor:** User
- **Requirement:** R6
- **Main steps:**
  1. User membuka app
  2. App membaca file penyimpanan
  3. App memuat semua tugas yang tersimpan
  4. App menampilkan "N tugas dimuat"
- **Wrong input:**
  - File belum ada: app membuat daftar tugas kosong
  - File rusak: app menampilkan "File tugas rusak, mulai dengan daftar kosong"