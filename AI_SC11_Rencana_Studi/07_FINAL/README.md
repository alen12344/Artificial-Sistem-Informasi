# ACADEMIC STUDY PLAN RECOMMENDATION SYSTEM (SC11)
### Sistem Rekomendasi Rencana Studi Mahasiswa Berbasis Knowledge-Based System (Forward & Backward Chaining)

**Institusi:** Universitas Dharma Wacana  
**Fakultas:** Ilmu Komputer  
**Program Studi:** S1 Sistem Informasi  
**Mata Kuliah:** Artificial Intelligence  
**Study Case:** SC11 - Academic Study Plan Recommendation  

---

## 1. Deskripsi Project
Project ini membangun sistem cerdas penasihat rencana studi semester (KRS) untuk membantu mahasiswa dan Dosen Pembimbing Akademik (DPA) dalam mengevaluasi kelayakan pengambilan mata kuliah. Sistem ini transparan, deterministik, dan dapat mempertanggungjawabkan setiap keputusan melalui jejak penalaran aturan (*Rule Trace*) dan pohon pembuktian goal (*Backward Proof Tree*).

Sistem menggunakan **Dual Inference Engine**:
1. **Forward Chaining (Data-Driven):** Menerima 5 fakta primer kondisi mahasiswa, mencocokkan premis rule, dan menghasilkan fakta turunan serta rekomendasi akhir.
2. **Backward Chaining (Goal-Driven):** Membuktikan secara hierarkis apakah goal `boleh_ambil` dapat tercapai berdasarkan fakta dasar yang tersedia.

---

## 2. Struktur Knowledge Base

### A. 5 Fakta Utama (Primary Facts)
- `semester_sesuai`: Semester penawaran mata kuliah sesuai dengan semester aktif mahasiswa.
- `prasyarat_lulus`: Mahasiswa telah lulus semua mata kuliah prasyarat yang ditentukan.
- `sks_mencukupi`: Sisa kuota SKS semester mencukupi untuk bobot mata kuliah ini.
- `tidak_bentrok`: Jadwal perkuliahan dan ujian tidak berbenturan dengan mata kuliah lain.
- `ipk_memadai`: Indeks Prestasi Kumulatif (IPK) mahasiswa memenuhi standar kelayakan minimum.

### B. 4 Baseline Rules (SC11)
- **R1:** `IF prasyarat_lulus AND ipk_memadai THEN syarat_akademik_ok`
- **R2:** `IF semester_sesuai AND tidak_bentrok THEN jadwal_ok`
- **R3:** `IF syarat_akademik_ok AND jadwal_ok AND sks_mencukupi THEN boleh_ambil`
- **R4:** `IF prasyarat_lulus THEN perlu_konsultasi`

### C. Catatan Audit Logika R4
Rule R4 berpotensi firing simultan saat kondisi ideal (seluruh syarat terpenuhi dan R3 menghasilkan `boleh_ambil`). Sistem mempertahankan R4 baseline sesuai panduan dosen dan menerapkan hierarki transparan: status utama adalah **BOLEH MENGAMBIL**, sedangkan firing R4 dicatat sebagai jejak mediasi dan audit.

---

## 3. Struktur Direktori Repository
```
AI_SC11_Rencana_Studi/
├── 00_DOKUMEN/
│   ├── Analisis_Project_SC11.docx
│   ├── Analisis_Project_SC11.pdf
│   └── Referensi/
│       ├── Project Rencana Studi.docx
│       └── Panduan Lengkap Project AI.docx
│
├── 01_M09/
│   ├── Analisis_M09.docx
│   └── SC11_Rencana_Studi_M09.ipynb
│
├── 02_M10/
│   ├── Knowledge_Base_M10.docx
│   └── SC11_Rencana_Studi_M10.ipynb
│
├── 03_M11/
│   ├── Implementasi_M11.docx
│   └── SC11_Rencana_Studi_M11.ipynb
│
├── 04_M12/
│   ├── Dokumentasi_Prototype.docx
│   └── SC11_Rencana_Studi_M12.ipynb
│
├── 05_M13/
│   ├── Testing_Evaluation.docx
│   └── SC11_Rencana_Studi_M13.ipynb
│
├── 06_NOTEBOOK/
│   └── FINAL_SC11_Rencana_Studi.ipynb
│
├── 07_FINAL/
│   ├── Laporan_Akhir_SC11.docx
│   ├── Laporan_Akhir_SC11.pdf
│   ├── Presentasi_SC11.pptx
│   ├── README.md
│   ├── requirements.txt
│   └── Source_Code/
│       ├── academic_advisor.py
│       └── app.py
│
└── 08_SCREENSHOTS/
    ├── 01_SETUP/
    ├── 02_ANALISIS/
    ├── 03_KNOWLEDGE_BASE/
    ├── 04_FORWARD_BACKWARD/
    ├── 05_PROTOTYPE/
    ├── 06_TESTING/
    └── 07_FINAL/
```

---

## 4. Cara Menjalankan Project

### A. Di Google Colab
1. Buka [Google Colab](https://colab.research.google.com).
2. Unggah file `06_NOTEBOOK/FINAL_SC11_Rencana_Studi.ipynb`.
3. Klik menu **Runtime** -> **Run all** (atau tekan `Ctrl + F9`).
4. Seluruh proses inisialisasi, inferensi, testing 10 kasus, dan demo akan berjalan otomatis.

### B. Di Komputer Lokal
1. Pastikan Python 3.11+ telah terpasang.
2. Buka terminal pada folder `07_FINAL`:
   ```bash
   pip install -r requirements.txt
   ```
3. Uji mesin inferensi:
   ```bash
   python Source_Code/academic_advisor.py
   ```
4. Jalankan prototype antarmuka Gradio:
   ```bash
   python Source_Code/app.py
   ```
5. Buka browser pada alamat `http://127.0.0.1:7860`.

---

## 5. Ringkasan Hasil Pengujian (10 Test Cases)
- **Total Test Cases:** 10 skenario komprehensif.
- **Hasil Sesuai (Pass):** 10 / 10.
- **Tingkat Kesesuaian Sistem:** **100.00%**.
- **Edge Cases Handled:** Input kosong (No rule fired) & Firing multi-kesimpulan (Audit R4).

