# PANDUAN TANYA JAWAB & PERSIAPAN PRESENTASI PROJECT AI (SC11)
## Academic Study Plan Recommendation System
**Institusi:** Universitas Dharma Wacana  
**Program Studi:** S1 Sistem Informasi  
**Mata Kuliah:** Artificial Intelligence  

Dokumen ini berisi daftar pertanyaan yang paling sering diajukan oleh dosen penguji beserta panduan jawaban akademis berbasis kode dan hasil pengujian riil sistem Anda.

---

### 1. PERTANYAAN: APA MASALAH UTAMA YANG DISELESAIKAN SISTEM INI?
**Jawaban Mahasiswa:**
> *"Masalah utama yang diselesaikan adalah tingginya risiko kesalahan pengambilan mata kuliah saat pengisian Kartu Rencana Studi (KRS) oleh mahasiswa S1 Sistem Informasi. Kesalahan umum meliputi: melanggar mata kuliah prasyarat, jadwal kelas/ujian yang bertabrakan (bentrok), serta kelebihan beban SKS di luar hak akademik berdasarkan IPK. Konsultasi manual dengan DPA memiliki kendala keterbatasan waktu perwalian. Sistem ini hadir sebagai asisten cerdas yang mengevaluasi kelayakan rencana studi secara transparan dan deterministik."*

---

### 2. PERTANYAAN: MENGAPA MASALAH INI COCOK DISELESAIKAN MENGGUNAKAN KNOWLEDGE-BASED SYSTEM (FORWARD & BACKWARD CHAINING), BUKAN MACHINE LEARNING (SEPERTI REGRESI ATAU NEURAL NETWORK)?
**Jawaban Mahasiswa:**
> *"Karena domain rencana studi akademik berbasis pada aturan kurikulum formal yang bersifat eksak, mutlak, dan deterministik (rule-governed). Dalam kebijakan akademik, tidak boleh ada ambiguitas atau probabilitas toleransi kesalahan seperti pada model black-box Machine Learning. Mahasiswa dan Dosen membutuhkan transparansi (Explainable AI) berupa **Rule Trace**, yaitu penjelasan logis langkah demi langkah mengapa suatu mata kuliah boleh diambil atau ditolak. Forward Chaining cocok untuk eksplorasi data-driven dari fakta profil mahasiswa, sementara Backward Chaining membuktikan hipotesis goal-driven apakah mahasiswa layak mengambil mata kuliah tersebut."*

---

### 3. PERTANYAAN: BAGAIMANA AUDIT KONSISTENSI LOGIKA RULE R4 DISELESAIKAN? KENAPA R4 BERPOTENSI KONFLIK?
**Jawaban Mahasiswa:**
> *"Berdasarkan panduan baseline SC11:
> - **R3:** IF syarat_akademik_ok AND jadwal_ok AND sks_mencukupi THEN boleh_ambil
> - **R4:** IF prasyarat_lulus THEN perlu_konsultasi
> 
> Potensi konflik terjadi saat kondisi ideal (seluruh 5 fakta terpenuhi): R3 aktif menghasilkan `boleh_ambil`, namun karena premis R4 hanya `prasyarat_lulus`, maka **R4 juga ikut aktif secara bersamaan** menghasilkan `perlu_konsultasi`. Secara semantik, mahasiswa yang sudah berhak mengambil tidak seharusnya diwajibkan konsultasi lagi.
> 
> Kami tidak menghapus R4 agar tetap patuh pada baseline dokumen tugas, melainkan menerapkan **Hierarki Prioritas Keputusan**: jika goal `boleh_ambil` tercapai, status rekomendasi utama sistem adalah **BOLEH MENGAMBIL**, sedangkan firing R4 dicatat secara transparan di dalam *Rule Trace* sebagai fungsi mediasi dan catatan audit."*

---

### 4. PERTANYAAN: BAGAIMANA PERBEDAAN CARA KERJA FORWARD CHAINING DAN BACKWARD CHAINING DI PROGRAM ANDA?
**Jawaban Mahasiswa:**
> *"1. **Forward Chaining (Data-Driven):** Dimulai dari 5 fakta awal mahasiswa. Sistem mengiterasi kumpulan aturan. Pada langkah 1, R1 aktif menghasilkan `syarat_akademik_ok`. Pada langkah 2, R2 aktif menghasilkan `jadwal_ok`. Pada langkah 3, R3 aktif menghasilkan `boleh_ambil`. Pada langkah 4, R4 aktif menghasilkan `perlu_konsultasi`.
> 
> 2. **Backward Chaining (Goal-Driven):** Dimulai dari pertanyaan target: 'Apakah mahasiswa boleh_ambil?'. Sistem mencari rule yang kesimpulannya `boleh_ambil` (yaitu R3). R3 memerlukan 3 subgoal: `syarat_akademik_ok`, `jadwal_ok`, dan `sks_mencukupi`. Sistem menelusuri secara rekursif: `syarat_akademik_ok` dibuktikan lewat R1 (`prasyarat_lulus` dan `ipk_memadai`), dan `jadwal_ok` dibuktikan lewat R2 (`semester_sesuai` dan `tidak_bentrok`). Karena seluruh rantai terbukti pada fakta dasar, maka goal `boleh_ambil` disimpulkan TRUE."*

---

### 5. PERTANYAAN: APA HASIL PENGUJIAN 10 TEST CASES DAN BAGAIMANA TINGKAT KESESUAIANNYA?
**Jawaban Mahasiswa:**
> *"Sistem diuji dengan 10 skenario uji yang mencakup: kondisi sukses lengkap, 5 variasi kegagalan tunggal (prasyarat, IPK, semester, SKS, jadwal), kegagalan ganda, kondisi multi-kesimpulan (audit R4), serta kondisi batas (*boundary case*) saat input kosong. Seluruh 10 kasus uji menghasilkan keputusan yang **100% sesuai (PASS)** antara Expected Output dan Actual Output program."*

---

### 6. PERTANYAAN: KAPAN SISTEM INI GAGAL ATAU APA KETERBATASAN SISTEM SAAT INI?
**Jawaban Mahasiswa:**
> *"Keterbatasan sistem saat ini ada dua:
> 1. Representasi fakta masih berbentuk biner (*Boolean True/False*). Sistem belum menerima input nilai IPK secara riil kontinu (misal: 3.42) atau sisa angka eksak kuota SKS (misal: 18 SKS).
> 2. Evaluasi mata kuliah saat ini dilakukan satu per satu (individual course), belum mengoptimasi paket kombinasi pemilihan seluruh mata kuliah dalam satu semester secara otomatis."*

---

### 7. PERTANYAAN: APA RENCANA PENGEMBANGAN JIKA PROYEK INI DILANJUTKAN KE TAHAP SKRIPSI ATAU PRODUKSI?
**Jawaban Mahasiswa:**
> *"1. Menerapkan **Fuzzy Logic (Mamdani)** untuk variabel IPK dan beban SKS agar transisi batas kelayakan lebih fleksibel dan adil.
> 2. Mengintegrasikan sistem dengan basis data **SIAKAD Universitas Dharma Wacana** melalui REST API, sehingga data prasyarat dan riwayat IPK mahasiswa dapat ditarik secara otomatis tanpa perlu dicentang manual.
> 3. Mengintegrasikan algoritma pencarian optimasi (*Constraint Satisfaction Problem / CSP*) untuk menyusun jadwal kuliah bebas bentrok secara otomatis untuk seluruh paket semester."*

