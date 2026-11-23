# PANDUAN LENGKAP PENGERJAAN & PENGGUNAAN PROJECT AI SC11
## Academic Study Plan Recommendation System
**Mata Kuliah:** Artificial Intelligence  
**Institusi:** Universitas Dharma Wacana  
**Program Studi:** S1 Sistem Informasi  

---

Panduan ini disusun secara bertahap dan menggunakan bahasa yang sederhana agar mahasiswa dapat memahami, mengoperasikan, menguji, dan mengumpulkan seluruh berkas project dari awal hingga akhir tanpa kebingungan.

---

### 1. CARA MEMBUKA PROJECT DI ANTIGRAVITY / WORKSPACE
1. Buka aplikasi Google Antigravity / editor pilihan Anda.
2. Pilih menu **File** -> **Open Folder...**.
3. Arahkan ke folder project: `c:\Users\ryzen\Downloads\alen\project-bunda`.
4. Anda akan melihat seluruh struktur folder terorganisasi di dalam direktori `AI_SC11_Rencana_Studi/`.

---

### 2. CARA MENJALANKAN SOURCE CODE DI KOMPUTER LOKAL
1. Buka terminal (PowerShell atau Command Prompt) di direktori project.
2. Pastikan Python sudah terinstal di komputer dengan mengetik:
   ```bash
   python --version
   ```
3. Pindah ke direktori final:
   ```bash
   cd AI_SC11_Rencana_Studi/07_FINAL
   ```
4. Pasang library yang dibutuhkan:
   ```bash
   pip install -r requirements.txt
   ```
5. Jalankan mesin inferensi untuk menguji Forward & Backward Chaining:
   ```bash
   python Source_Code/academic_advisor.py
   ```
6. Jalankan antarmuka prototype interaktif Gradio:
   ```bash
   python Source_Code/app.py
   ```

---

### 3. CARA MEMBUAT FOLDER DI GOOGLE DRIVE
1. Buka browser (Google Chrome atau Microsoft Edge).
2. Kunjungi alamat: [https://drive.google.com](https://drive.google.com).
3. Login menggunakan akun Google Anda.
4. Klik tombol **+ Baru (+ New)** di pojok kiri atas -> pilih **Folder baru (New folder)**.
5. Beri nama folder: `PROJECT_AI_SC11`.
6. Di dalam folder tersebut, Anda dapat mengunggah seluruh folder `AI_SC11_Rencana_Studi` agar tersimpan aman di cloud.

---

### 4. CARA MEMBUAT GOOGLE COLAB BARU
1. Buka tab baru di browser dan ketik alamat: [https://colab.research.google.com](https://colab.research.google.com).
2. Jika diminta login, masuklah dengan akun Google Anda.
3. Pada jendela pop-up awal, klik tab **Upload (Unggah)**.
4. Atau jika sudah berada di halaman utama Colab, klik menu **File** -> **New notebook (Notebook baru)**.

---

### 5. CARA MENGUNGGAH NOTEBOOK KE GOOGLE COLAB
1. Di halaman Google Colab, pilih menu **File** -> **Upload notebook (Unggah notebook)**.
2. Klik tombol **Browse (Jelajahi)**.
3. Masuk ke folder laptop Anda:
   - Untuk tugas per minggu: pilih `AI_SC11_Rencana_Studi/01_M09/SC11_Rencana_Studi_M09.ipynb` (dan seterusnya untuk M10, M11, M12, M13).
   - Untuk notebook evaluasi utuh: pilih `AI_SC11_Rencana_Studi/06_NOTEBOOK/FINAL_SC11_Rencana_Studi.ipynb`.
4. Tunggu beberapa detik hingga notebook terbuka di layar browser Anda.

---

### 6. CARA MENJALANKAN SETIAP CELL DI COLAB
1. Setiap kotak abu-abu yang berisi kode Python disebut **Code Cell**.
2. Untuk menjalankan satu cell:
   - Klik di dalam kotak kode tersebut.
   - Klik tombol **Play (▶)** di sebelah kiri kotak, atau tekan tombol **Shift + Enter** pada keyboard.
3. Tunggu hingga muncul tanda centang hijau di samping tombol play.
4. Pastikan Anda menjalankan cell **secara berurutan dari atas ke bawah** (jangan melompati cell, agar variabel didefinisikan dengan benar).

---

### 7. CARA MENGINSTAL LIBRARY DI COLAB
Jika membuka notebook baru yang memerlukan library tambahan, buat cell baru di paling atas dan jalankan:
```python
!pip install -q networkx matplotlib pandas numpy gradio
```
Tanda seru (`!`) memberi tahu Colab bahwa perintah tersebut dijalankan langsung di terminal sistem cloud Google Colab.

---

### 8. CARA MENJALANKAN ALGORITMA FORWARD & BACKWARD CHAINING
1. Pada notebook Minggu 11 atau notebook Final, scroll ke bagian **Cell Algoritma**.
2. Jalankan cell yang memuat fungsi `forward_chaining(initial_facts, rules)`.
3. Jalankan cell yang memuat fungsi `backward_chaining(goal, initial_facts, rules)`.
4. Anda akan melihat output terminal di bawah cell menampilkan:
   - Daftar fakta yang berhasil dihasilkan.
   - Urutan rule yang aktif (Rule Trace).
   - Pohon pembuktian rekursif goal `boleh_ambil`.

---

### 9. CARA MEMBUKA PROTOTYPE GRADIO
1. Jalankan cell yang memuat kode `demo.launch()`.
2. Gradio akan otomatis menampilkan antarmuka web tepat di bawah cell Google Colab.
3. Anda juga akan diberikan link lokal (misal `http://127.0.0.1:7860`) dan link publik jika mengaktifkan `share=True`.
4. Pada form tersebut, Anda cukup mencentang kondisi akademik mahasiswa lalu klik tombol **Proses Rekomendasi AI**.

---

### 10. CARA MENGUJI SISTEM DENGAN PRESET KASUS
1. Pada antarmuka Gradio atau cell evaluasi, gunakan tombol preset:
   - **Preset 1 (Lengkap):** Menguji kondisi ideal di mana seluruh 5 syarat terpenuhi -> hasil: *Boleh Mengambil*.
   - **Preset 2 (Prasyarat Gagal):** Menguji jika belum lulus prasyarat -> hasil: *Tidak Memenuhi Syarat*.
   - **Preset 3 (Jadwal Bentrok):** Menguji bentrok jadwal -> hasil: *Perlu Konsultasi DPA*.
   - **Preset 4 (Butuh Konsultasi):** Menguji kondisi prasyarat lulus tapi syarat lain kurang -> hasil: *Perlu Konsultasi DPA*.
   - **Preset 5 (Kosong):** Menguji tanpa memilih fakta -> hasil: *Tidak Memenuhi Syarat* (Graceful fallback).

---

### 11. CARA MENGAMBIL SCREENSHOT BUKTI PENGERJAAN
1. **Di Windows:** Tekan tombol **Windows + Shift + S** pada keyboard.
2. Drag kursor pada area layar yang ingin di-screenshot (misalnya hasil Colab atau tampilan Gradio).
3. Buka folder `AI_SC11_Rencana_Studi/08_SCREENSHOTS/` sesuai kategorinya:
   - `01_SETUP`: Screenshot Colab terhubung.
   - `02_ANALISIS`: Screenshot tabel PEAS.
   - `03_KNOWLEDGE_BASE`: Screenshot tabel rule & diagram.
   - `04_FORWARD_BACKWARD`: Screenshot trace eksekusi.
   - `05_PROTOTYPE`: Screenshot form Gradio dan 3 status keputusan.
   - `06_TESTING`: Screenshot tabel evaluasi 10 test cases.
   - `07_FINAL`: Screenshot notebook final dan dokumen laporan.
4. Simpan gambar dalam format PNG dengan nama deskriptif.

---

### 12. CARA MENYIMPAN HASIL DAN DOKUMEN
- Dokumen laporan telah dibuat dalam format akademik resmi:
  - Format Word: `07_FINAL/Laporan_Akhir_SC11.docx`
  - Format PDF: `07_FINAL/Laporan_Akhir_SC11.pdf`
- Dokumen analisis proyek: `00_DOKUMEN/Analisis_Project_SC11.docx` dan `.pdf`
- Slide presentasi: `07_FINAL/Presentasi_SC11.pptx`

---

### 13. CARA MENJALANKAN ULANG SELURUH NOTEBOOK (RUN ALL)
Jika Anda ingin mendemonstrasikan sistem kepada Dosen penguji secara langsung dari kondisi bersih (*clean state*):
1. Buka notebook di Google Colab.
2. Klik menu **Runtime** di bilah atas.
3. Pilih **Restart session (Mulai ulang sesi)**.
4. Setelah runtime terhubung kembali, klik **Runtime** -> **Run all (Jalankan semua)** atau tekan tombol pintas **Ctrl + F9**.
5. Colab akan mengeksekusi semua cell dari baris pertama hingga terakhir tanpa error.

---

### 14. CARA MENGATASI ERROR (TROUBLESHOOTING)
| Pesan Error | Penyebab | Solusi Praktis |
|---|---|---|
| `ModuleNotFoundError: No module named 'gradio'` | Library belum terinstal di sesi Colab saat ini | Tambahkan cell baru `!pip install -q -U gradio` lalu jalankan ulang import. |
| `NameError: name 'rules' is not defined` | Cell inisialisasi belum dijalankan sebelum pemanggilan | Jalankan cell dari atas secara berurutan atau klik **Runtime -> Run all**. |
| `TypeError: unhashable type: 'list'` | Memasukkan tipe data list ke dalam `set()` | Gunakan `set(list_variabel)` atau pastikan elemen berbentuk string. |
| Gradio tidak muncul di Colab | Sesi Colab terputus (*timeout*) | Klik tombol **Reconnect** di pojok kanan atas, lalu jalankan ulang cell `demo.launch()`. |

---

### 15. CARA MENGUMPULKAN FILE PROJECT
1. Seluruh hasil pekerjaan telah dikemas rapi dalam satu arsip terkompresi:
   `AI_SC11_Rencana_Studi.zip`
2. Jika dosen meminta pengumpulan bertahap dengan format kelas:
   - Minggu 9: `5SIP1_K01_SC11_M09.zip` (berisi folder 01_M09)
   - Minggu 10: `5SIP1_K01_SC11_M10.zip` (berisi folder 02_M10)
   - Minggu 11: `5SIP1_K01_SC11_M11.zip` (berisi folder 03_M11)
   - Minggu 12: `5SIP1_K01_SC11_M12.zip` (berisi folder 04_M12)
   - Minggu 13: `5SIP1_K01_SC11_M13.zip` (berisi folder 05_M13)
   - Final: `5SIP1_K01_SC11_FINAL.zip` atau `AI_SC11_Rencana_Studi.zip` (berisi seluruh folder lengkap dari 00 hingga 08).
3. Unggah file ZIP tersebut ke Google Drive atau sistem e-learning kampus (LMS) sesuai instruksi dosen pengampu.

