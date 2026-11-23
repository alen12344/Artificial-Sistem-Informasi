"""
Script to generate all standard Jupyter Notebooks for SC11:
- SC11_Rencana_Studi_M09.ipynb
- SC11_Rencana_Studi_M10.ipynb
- SC11_Rencana_Studi_M11.ipynb
- SC11_Rencana_Studi_M12.ipynb
- SC11_Rencana_Studi_M13.ipynb
- FINAL_SC11_Rencana_Studi.ipynb
"""

import json
import os

def create_notebook(cells):
    return {
        "cells": cells,
        "metadata": {
            "colab": {
                "name": "Academic Study Plan Recommendation (SC11)",
                "provenance": []
            },
            "kernelspec": {
                "display_name": "Python 3",
                "name": "python3"
            },
            "language_info": {
                "name": "python",
                "version": "3.11"
            }
        },
        "nbformat": 4,
        "nbformat_minor": 0
    }

def md_cell(source):
    if isinstance(source, list):
        src = [s if s.endswith("\n") else s + "\n" for s in source]
    else:
        src = [s + "\n" for s in source.split("\n")]
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": src
    }

def code_cell(source):
    if isinstance(source, list):
        src = [s if s.endswith("\n") else s + "\n" for s in source]
    else:
        src = [s + "\n" for s in source.split("\n")]
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": src
    }

# ==========================================
# 1. NOTEBOOK M09: Setup & Project Analysis
# ==========================================
def build_m09_notebook():
    cells = [
        md_cell("""# PROJECT ARTIFICIAL INTELLIGENCE - STUDY CASE 11 (SC11)
## MINGGU 9: PROJECT KICKOFF, PROBLEM ANALYSIS, DAN INTELLIGENT AGENT
**Judul Project:** Academic Study Plan Recommendation System  
**Institusi:** Universitas Dharma Wacana  
**Program Studi:** S1 Sistem Informasi  
**Mata Kuliah:** Artificial Intelligence  

---
### 1.1 Identitas Mahasiswa
- **Nama Kelompok / Mahasiswa:** Tim Mahasiswa S1 Sistem Informasi Universitas Dharma Wacana
- **Study Case:** SC11 - Academic Study Plan Recommendation
- **Platform Utama:** Google Colab + Python
"""),
        code_cell("""# Cell 1: Verifikasi Lingkungan Runtime Google Colab
print("==================================================")
print("PROJECT AI SC11: ACADEMIC STUDY PLAN RECOMMENDATION")
print("Status: Runtime Google Colab Berhasil Terhubung!")
print("Institusi: Universitas Dharma Wacana - S1 Sistem Informasi")
print("==================================================")
"""),
        md_cell("""---
### 1.2 Latar Belakang Project
Dalam siklus akademik perguruan tinggi, penyusunan Rencana Studi Semester (KRS) merupakan proses krusial yang menentukan keberhasilan dan ketepatan masa studi mahasiswa. Seringkali mahasiswa menghadapi kendala:
1. Ketidakpahaman terhadap mata kuliah prasyarat (pre-requisite).
2. Kesalahan dalam memilih jadwal kuliah yang berbenturan (jadwal bentrok).
3. Batasan kuota SKS yang tidak diperhitungkan berdasarkan capaian IPK semester sebelumnya.
4. Pengambilan mata kuliah di luar semester penawaran yang dianjurkan dalam kurikulum.

Akibatnya, mahasiswa sering mengalami pembatalan mata kuliah di tengah jalan, kegagalan akademik, hingga keterlambatan kelulusan. Oleh karena itu, dibutuhkan sebuah sistem rekomendasi cerdas berbasis kecerdasan buatan (*Knowledge-Based System*) yang dapat mengevaluasi kelayakan rencana studi secara transparan dan akurat.
"""),
        md_cell("""---
### 1.3 Identifikasi dan Rumusan Masalah
- **Identifikasi Masalah:**
  1. Penentuan rencana studi masih dilakukan secara manual dan rentan kesalahan (*human error*).
  2. Keterbatasan waktu konsultasi langsung antara mahasiswa dan Dosen Pembimbing Akademik (DPA).
  3. Mahasiswa tidak memiliki alat transparan yang menjelaskan alasan mengapa suatu mata kuliah belum boleh diambil.
- **Rumusan Masalah:**
  "Bagaimana merancang dan mengimplementasikan sistem rekomendasi rencana studi akademik cerdas berbasis *Knowledge-Based System* menggunakan metode *Forward Chaining* dan *Backward Chaining* agar mahasiswa mendapatkan rekomendasi kelayakan mata kuliah secara transparan, akurat, dan dapat dijelaskan jejak penalarannya?"
- **Problem Statement:**
  Kondisi saat ini: Mahasiswa sering kesulitan memastikan apakah seluruh prasyarat dan batasan akademik telah terpenuhi saat mengisi rencana studi.  
  Masalah: Terjadi bentrok jadwal, pelanggaran prasyarat, dan kelebihan kuota SKS yang merugikan proses akademik.  
  Kebutuhan sistem: Sistem cerdas yang menerima fakta akademik mahasiswa dan menghasilkan rekomendasi kelayakan (*boleh_ambil*, *perlu_konsultasi*, atau *tidak memenuhi syarat*) disertai alasan dan *rule trace*.
"""),
        md_cell("""---
### 1.4 Tujuan dan Manfaat Project
- **Tujuan:**
  1. Mengidentifikasi fakta dan rule akademik yang menentukan kelayakan pengambilan mata kuliah.
  2. Membangun *Knowledge Base* yang memodelkan kebijakan kurikulum akademik.
  3. Mengimplementasikan algoritma *Forward Chaining* (penalaran data-driven) dan *Backward Chaining* (pembuktian goal-driven).
  4. Mengembangkan antarmuka prototype interaktif berbasis Gradio.
  5. Melakukan pengujian minimal 10 test case serta evaluasi performa sistem.
- **Manfaat:**
  1. Membantu mahasiswa menyusun rencana studi secara mandiri dan terencana.
  2. Mengurangi beban administrasi DPA dalam pengecekan syarat-syarat teknis.
  3. Menjamin transparansi keputusan akademik dengan *rule trace* yang jelas.
"""),
        md_cell("""---
### 1.5 Intelligent Agent dan PEAS
Agent dalam project ini dirancang sebagai *Goal-Based & Knowledge-Based Agent*.
Berikut adalah spesifikasi **PEAS**:

| Komponen | Deskripsi dalam Kasus SC11 |
|---|---|
| **Performance Measure (Ukuran Keberhasilan)** | 1. Akurasi rekomendasi kelayakan (100% konsisten dengan aturan kurikulum).<br>2. Transparansi keputusan (*Rule trace* lengkap dan mudah dipahami).<br>3. Waktu inferensi cepat (< 0.1 detik).<br>4. Keberhasilan membuktikan goal *boleh_ambil* tanpa loop logika. |
| **Environment (Lingkungan Kerja)** | Lingkungan akademik perguruan tinggi (Kurikulum S1 Sistem Informasi Universitas Dharma Wacana, sistem informasi akademik/KRS, jadwal kuliah, data histori kelulusan prasyarat mahasiswa). Karakteristik lingkungan: *Fully Observable, Deterministic, Static, Discrete*. |
| **Actuators (Aksi/Keluaran)** | 1. Status rekomendasi: *Boleh Mengambil*, *Perlu Konsultasi DPA*, atau *Tidak Memenuhi Syarat*.<br>2. Penjelasan alasan dan daftar syarat yang belum terpenuhi.<br>3. Visualisasi pohon jejak penalaran (*Rule Trace*). |
| **Sensors (Input/Persepsi)** | Antarmuka pemilihan fakta akademik: `semester_sesuai`, `prasyarat_lulus`, `sks_mencukupi`, `tidak_bentrok`, `ipk_memadai`. |
"""),
        code_cell("""# Cell 2: Inisialisasi Data Awal Fakta dan Library
import pandas as pd
import numpy as np

print("Library pandas dan numpy siap digunakan.")
primary_facts = [
    "semester_sesuai",
    "prasyarat_lulus",
    "sks_mencukupi",
    "tidak_bentrok",
    "ipk_memadai"
]

df_facts = pd.DataFrame({
    "No": range(1, len(primary_facts) + 1),
    "Kode Fakta": primary_facts,
    "Deskripsi": [
        "Semester penawaran mata kuliah sesuai semester aktif mahasiswa",
        "Mahasiswa telah lulus seluruh mata kuliah prasyarat",
        "Sisa kuota SKS mencukupi untuk mengambil mata kuliah ini",
        "Jadwal kuliah dan ujian tidak bertabrakan dengan mata kuliah lain",
        "IPK mahasiswa memenuhi standar minimum penawaran"
    ]
})
df_facts
"""),
        md_cell("""---
### 1.6 Daftar 10 Skenario Awal untuk Pengujian
Untuk memastikan sistem teruji secara komprehensif, disiapkan 10 skenario awal:

| No | Nama Skenario | Fakta Input Terpenuhi | Expected Output | Alasan Pengujian |
|---|---|---|---|---|
| 1 | Kasus Ideal Lengkap | Semua 5 fakta terpenuhi | Boleh Ambil | Menguji kondisi sukses penuh (happy path) |
| 2 | Prasyarat Tidak Lulus | Semua terpenuhi kecuali `prasyarat_lulus` | Tidak Memenuhi Syarat | Prasyarat adalah syarat mutlak akademik |
| 3 | IPK Tidak Memadai | Semua terpenuhi kecuali `ipk_memadai` | Perlu Konsultasi | Uji kondisi syarat akademik gagal |
| 4 | Semester Tidak Sesuai | Semua terpenuhi kecuali `semester_sesuai` | Perlu Konsultasi | Uji kondisi kelayakan jadwal gagal |
| 5 | SKS Tidak Mencukupi | Semua terpenuhi kecuali `sks_mencukupi` | Perlu Konsultasi | Kuota SKS membatasi pengambilan |
| 6 | Jadwal Bentrok | Semua terpenuhi kecuali `tidak_bentrok` | Perlu Konsultasi | Bentrok jadwal menghalangi pengambilan |
| 7 | Fakta Tidak Lengkap | Hanya `prasyarat_lulus` dan `ipk_memadai` | Perlu Konsultasi | Uji inferensi intermediate fact saja |
| 8 | Kombinasi Gagal Ganda | `prasyarat_lulus` gagal dan `tidak_bentrok` gagal | Tidak Memenuhi Syarat | Uji ketahanan terhadap kegagalan ganda |
| 9 | Multi-Kesimpulan (Audit R4) | Semua 5 fakta terpenuhi | Boleh Ambil (dengan catatan audit R4) | Uji firing simultan R3 dan R4 |
| 10 | Tidak Ada Fakta (Kosong) | Tidak ada fakta dipilih (0 fakta) | Tidak Memenuhi Syarat (No Rule Fired) | Uji boundary edge case saat input kosong |
"""),
        code_cell("""# Cell 3: Verifikasi Daftar Skenario Awal
test_scenarios = [
    {"no": 1, "name": "Kasus Ideal Lengkap", "facts": ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"], "expected": "Boleh Ambil"},
    {"no": 2, "name": "Prasyarat Tidak Lulus", "facts": ["semester_sesuai", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"], "expected": "Tidak Memenuhi Syarat"},
    {"no": 3, "name": "IPK Tidak Memadai", "facts": ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok"], "expected": "Perlu Konsultasi"},
    {"no": 4, "name": "Semester Tidak Sesuai", "facts": ["prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"], "expected": "Perlu Konsultasi"},
    {"no": 5, "name": "SKS Tidak Mencukupi", "facts": ["semester_sesuai", "prasyarat_lulus", "tidak_bentrok", "ipk_memadai"], "expected": "Perlu Konsultasi"},
    {"no": 6, "name": "Jadwal Bentrok", "facts": ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "ipk_memadai"], "expected": "Perlu Konsultasi"},
    {"no": 7, "name": "Fakta Tidak Lengkap", "facts": ["prasyarat_lulus", "ipk_memadai"], "expected": "Perlu Konsultasi"},
    {"no": 8, "name": "Kombinasi Gagal Ganda", "facts": ["semester_sesuai", "sks_mencukupi"], "expected": "Tidak Memenuhi Syarat"},
    {"no": 9, "name": "Multi-Kesimpulan (Audit R4)", "facts": ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"], "expected": "Boleh Ambil"},
    {"no": 10, "name": "Input Kosong", "facts": [], "expected": "Tidak Memenuhi Syarat"}
]
df_scenarios = pd.DataFrame(test_scenarios)
print("10 Skenario Pengujian Berhasil Diinisialisasi:")
df_scenarios[["no", "name", "expected"]]
"""),
        md_cell("""---
### 1.7 Kesimpulan Minggu 9
1. Analisis permasalahan rencana studi telah dirumuskan dengan jelas sesuai konteks mahasiswa S1 Sistem Informasi Universitas Dharma Wacana.
2. Spesifikasi Intelligent Agent PEAS telah ditetapkan secara terstruktur.
3. Telah dirumuskan 5 fakta utama dan 10 skenario pengujian komprehensif yang siap diimplementasikan pada tahap representasi pengetahuan di Minggu 10.
""")
    ]
    return create_notebook(cells)


# ==========================================
# 2. NOTEBOOK M10: Knowledge Representation
# ==========================================
def build_m10_notebook():
    cells = [
        md_cell("""# PROJECT ARTIFICIAL INTELLIGENCE - STUDY CASE 11 (SC11)
## MINGGU 10: KNOWLEDGE REPRESENTATION (FACT, RULE, & KNOWLEDGE BASE)
**Judul Project:** Academic Study Plan Recommendation System  
**Institusi:** Universitas Dharma Wacana  
**Program Studi:** S1 Sistem Informasi  
**Mata Kuliah:** Artificial Intelligence  

---
### 2.1 Konsep Representasi Pengetahuan
Representasi pengetahuan dalam *Knowledge-Based System* bertujuan memodelkan fakta dan logika penalaran manusia (dosen penasihat akademik) ke dalam struktur yang dapat dipahami dan diproses secara komputasional oleh komputer.
"""),
        code_cell("""# Cell 1: Definisi 5 Fakta Utama (Primary Facts)
primary_facts = {
    "semester_sesuai": "Mata kuliah ditawarkan pada semester yang sesuai dengan semester aktif mahasiswa",
    "prasyarat_lulus": "Mahasiswa telah menyelesaikan dan lulus seluruh mata kuliah prasyarat",
    "sks_mencukupi": "Sisa kuota SKS semester mahasiswa mencukupi untuk mengambil mata kuliah ini",
    "tidak_bentrok": "Jadwal kuliah dan jadwal ujian tidak berbenturan dengan mata kuliah lain",
    "ipk_memadai": "Indeks Prestasi Kumulatif (IPK) mahasiswa memenuhi standar kelayakan minimum"
}

print("DAFTAR 5 FAKTA UTAMA (PRIMARY FACTS):")
for k, v in primary_facts.items():
    print(f"- {k:<18}: {v}")
"""),
        md_cell("""---
### 2.2 Baseline Rules (Panduan SC11)
Berdasarkan panduan praktikum SC11, terdapat 4 baseline rules:

- **R1:** IF `prasyarat_lulus` AND `ipk_memadai` THEN `syarat_akademik_ok`
- **R2:** IF `semester_sesuai` AND `tidak_bentrok` THEN `jadwal_ok`
- **R3:** IF `syarat_akademik_ok` AND `jadwal_ok` AND `sks_mencukupi` THEN `boleh_ambil`
- **R4:** IF `prasyarat_lulus` THEN `perlu_konsultasi`

Fakta Turunan (Intermediate & Goal Facts):
- `syarat_akademik_ok`: Fakta perantara kelayakan akademik
- `jadwal_ok`: Fakta perantara kelayakan jadwal perkuliahan
- `boleh_ambil`: Kesimpulan final bahwa mahasiswa direkomendasikan mengambil mata kuliah
- `perlu_konsultasi`: Kesimpulan mediasi bahwa mahasiswa perlu berkonsultasi ke DPA
"""),
        code_cell("""# Cell 2: Penyusunan Baseline Knowledge Base dalam Struktur Python
baseline_rules = [
    {
        "id": "R1",
        "if": ["prasyarat_lulus", "ipk_memadai"],
        "then": "syarat_akademik_ok",
        "desc": "Kelayakan akademik terpenuhi jika prasyarat lulus dan IPK memadai."
    },
    {
        "id": "R2",
        "if": ["semester_sesuai", "tidak_bentrok"],
        "then": "jadwal_ok",
        "desc": "Kelayakan jadwal terpenuhi jika semester sesuai dan jadwal tidak bentrok."
    },
    {
        "id": "R3",
        "if": ["syarat_akademik_ok", "jadwal_ok", "sks_mencukupi"],
        "then": "boleh_ambil",
        "desc": "Mahasiswa boleh mengambil mata kuliah jika syarat akademik, jadwal, dan SKS terpenuhi."
    },
    {
        "id": "R4",
        "if": ["prasyarat_lulus"],
        "then": "perlu_konsultasi",
        "desc": "Mahasiswa yang lulus prasyarat namun belum memenuhi semua syarat otomatis perlu konsultasi DPA."
    }
]

print("=== BASELINE KNOWLEDGE BASE (SC11) ===")
for r in baseline_rules:
    print(f"[{r['id']}] IF {' AND '.join(r['if'])} THEN {r['then']}")
    print(f"     Deskripsi: {r['desc']}")
"""),
        md_cell("""---
### 2.3 Audit Konsistensi Logika Rule (Analisis Khusus Rule R4)
**PENTING: Audit Logika R4**
1. **Analisis Potensi Konflik:**
   Pada kondisi di mana mahasiswa memenuhi seluruh fakta (`semester_sesuai`, `prasyarat_lulus`, `sks_mencukupi`, `tidak_bentrok`, `ipk_memadai`):
   - Rule R1 akan firing -> menghasilkan `syarat_akademik_ok`.
   - Rule R2 akan firing -> menghasilkan `jadwal_ok`.
   - Rule R3 akan firing -> menghasilkan goal final `boleh_ambil`.
   - Namun karena premis R4 hanya `prasyarat_lulus`, maka **Rule R4 JUGA AKAN FIRING** secara simultan -> menghasilkan `perlu_konsultasi`.
2. **Implikasi Semantik:**
   Secara logika akademik, jika mahasiswa telah mendapatkan keputusan `boleh_ambil` secara penuh, maka rekomendasi `perlu_konsultasi` menjadi redundan atau membingungkan pengguna jika disajikan tanpa konteks hierarki keputusan.
3. **Solusi Transparan:**
   Sistem tetap mempertahankan Rule R4 baseline sesuai panduan dosen, namun pada modul keputusan:
   - Diberikan hierarki prioritas keputusan: Jika `boleh_ambil` tercapai, status keputusan utama adalah **BOLEH MENGAMBIL**, dan firing R4 dicatat sebagai catatan audit.
   - Jika `boleh_ambil` TIDAK tercapai tetapi `perlu_konsultasi` aktif, maka status keputusan menjadi **PERLU KONSULTASI DPA**.
"""),
        code_cell("""# Cell 3: Diagram Representasi Pengetahuan (Fact -> Rule -> Conclusion)
print(\"\"\"
DIAGRAM ALIR PENGETAHUAN (KNOWLEDGE FLOW):

[prasyarat_lulus] ----+
                      |---> [ R1 ] ---> [syarat_akademik_ok] ----+
[ipk_memadai] --------+                                         |
                                                                |---> [ R3 ] ---> [[ boleh_ambil ]] (GOAL)
[semester_sesuai] ----+                                         |
                      |---> [ R2 ] ---> [jadwal_ok] ------------+
[tidak_bentrok] ------+                                         |
                                                                |
[sks_mencukupi] ------------------------------------------------+

[prasyarat_lulus] ----------> [ R4 ] -------------------------------------------> [[ perlu_konsultasi ]]
\"\"\")
"""),
        code_cell("""# Cell 4: Uji Coba Minimal 3 Kombinasi Fakta Awal
def simple_eval(input_facts, rules):
    facts = set(input_facts)
    fired = []
    changed = True
    while changed:
        changed = False
        for r in rules:
            if set(r['if']).issubset(facts) and r['then'] not in facts:
                facts.add(r['then'])
                fired.append(f"{r['id']} -> {r['then']}")
                changed = True
    return facts, fired

# Kombinasi 1: Semua fakta terpenuhi
c1_in = ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"]
c1_out, c1_fired = simple_eval(c1_in, baseline_rules)

# Kombinasi 2: Prasyarat lulus tapi jadwal bentrok
c2_in = ["prasyarat_lulus", "ipk_memadai", "sks_mencukupi"]
c2_out, c2_fired = simple_eval(c2_in, baseline_rules)

# Kombinasi 3: Prasyarat tidak lulus
c3_in = ["semester_sesuai", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"]
c3_out, c3_fired = simple_eval(c3_in, baseline_rules)

print("Kombinasi 1 (Semua Fakta):")
print("  Rule fired:", c1_fired)
print("  Kesimpulan:", c1_out - set(c1_in))

print("\\nKombinasi 2 (Jadwal Bentrok):")
print("  Rule fired:", c2_fired)
print("  Kesimpulan:", c2_out - set(c2_in))

print("\\nKombinasi 3 (Prasyarat Tidak Lulus):")
print("  Rule fired:", c3_fired)
print("  Kesimpulan:", c3_out - set(c3_in))
"""),
        md_cell("""---
### 2.4 Kesimpulan Minggu 10
1. Representasi pengetahuan telah diformulasikan ke dalam 5 fakta primer dan 4 baseline rules dalam Python.
2. Dilakukan audit logika mendalam terhadap Rule R4 dan solusinya dirancang secara transparan.
3. Tiga kombinasi fakta awal telah diuji dan membuktikan bahwa representasi pengetahuan siap diintegrasikan dengan algoritma inferensi formal di Minggu 11.
""")
    ]
    return create_notebook(cells)


# ==========================================
# 3. NOTEBOOK M11: Forward & Backward Chaining
# ==========================================
def build_m11_notebook():
    cells = [
        md_cell("""# PROJECT ARTIFICIAL INTELLIGENCE - STUDY CASE 11 (SC11)
## MINGGU 11: IMPLEMENTASI ALGORITMA FORWARD & BACKWARD CHAINING
**Judul Project:** Academic Study Plan Recommendation System  
**Institusi:** Universitas Dharma Wacana  
**Program Studi:** S1 Sistem Informasi  
**Mata Kuliah:** Artificial Intelligence  

---
### 3.1 Teori Penalaran (Inference Engine)
1. **Forward Chaining (Data-Driven):**  
   Penalaran bergerak maju mulai dari fakta-fakta awal yang diketahui, mencocokkannya dengan premis (IF) setiap rule, mengaktifkan (*firing*) rule yang cocok, menghasilkan fakta baru, dan mengulang proses sampai tidak ada lagi rule yang dapat aktif.
2. **Backward Chaining (Goal-Driven):**  
   Penalaran bergerak mundur mulai dari hipotesis / goal yang ingin dibuktikan (misal: *boleh_ambil*), mencari rule yang kesimpulannya (THEN) adalah goal tersebut, kemudian membuktikan secara rekursif apakah seluruh kondisi premisnya dapat dipenuhi oleh fakta awal atau subgoal turunan.
"""),
        code_cell("""# Cell 1: Inisialisasi Knowledge Base
rules = [
    {
        "id": "R1",
        "if": ["prasyarat_lulus", "ipk_memadai"],
        "then": "syarat_akademik_ok",
        "desc": "Kelayakan akademik terpenuhi jika prasyarat lulus dan IPK memadai."
    },
    {
        "id": "R2",
        "if": ["semester_sesuai", "tidak_bentrok"],
        "then": "jadwal_ok",
        "desc": "Kelayakan jadwal terpenuhi jika semester sesuai dan jadwal tidak bentrok."
    },
    {
        "id": "R3",
        "if": ["syarat_akademik_ok", "jadwal_ok", "sks_mencukupi"],
        "then": "boleh_ambil",
        "desc": "Mahasiswa boleh mengambil mata kuliah jika syarat akademik, jadwal, dan SKS terpenuhi."
    },
    {
        "id": "R4",
        "if": ["prasyarat_lulus"],
        "then": "perlu_konsultasi",
        "desc": "Mahasiswa yang lulus prasyarat namun belum memenuhi seluruh syarat otomatis perlu konsultasi DPA."
    }
]
print(f"Knowledge Base aktif dengan {len(rules)} rules.")
"""),
        code_cell("""# Cell 2: Implementasi Fungsi Forward Chaining Lengkap
def forward_chaining(initial_facts, rules):
    facts = set(initial_facts)
    fired_history = []
    changed = True
    step = 1

    while changed:
        changed = False
        for rule in rules:
            conditions = set(rule['if'])
            conclusion = rule['then']
            
            # Jika seluruh kondisi premis ada di fakta dan kesimpulan belum dicatat
            if conditions.issubset(facts) and conclusion not in facts:
                facts.add(conclusion)
                fired_history.append({
                    "step": step,
                    "rule_id": rule['id'],
                    "if": rule['if'],
                    "then": conclusion,
                    "desc": rule['desc']
                })
                step += 1
                changed = True

    return facts, fired_history

# Uji Coba Forward Chaining
sample_facts = ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"]
final_facts, fired_rules = forward_chaining(sample_facts, rules)

print("HASIL FORWARD CHAINING:")
print("Fakta Awal:", sample_facts)
print("Fakta Akhir Terbentuk:", sorted(list(final_facts)))
print("\\nJEJAK RULE (RULE TRACE):")
for r in fired_rules:
    print(f"Langkah {r['step']}: {r['rule_id']} aktif -> IF ({' AND '.join(r['if'])}) THEN '{r['then']}'")
"""),
        code_cell("""# Cell 3: Implementasi Fungsi Backward Chaining Lengkap
def backward_chaining(goal, initial_facts, rules, visited=None, depth=0):
    if visited is None:
        visited = set()
    
    indent = "  " * depth
    proof = []

    # Kondisi 1: Goal langsung ada pada fakta awal
    if goal in initial_facts:
        return True, [f"{indent}[FAKTA DASAR] '{goal}' telah terpenuhi dalam profil mahasiswa."]

    # Deteksi siklus loop
    if goal in visited:
        return False, [f"{indent}[LOOP] '{goal}' berulang dalam rantai inferensi."]

    visited.add(goal)

    # Cari rule yang menghasilkan goal ini
    candidates = [r for r in rules if r['then'] == goal]
    if not candidates:
        return False, [f"{indent}[GAGAL] Tidak ada rule yang menghasilkan kesimpulan '{goal}'."]

    for rule in candidates:
        proof.append(f"{indent}[EVALUASI {rule['id']}] Mencoba membuktikan '{goal}' melalui {rule['id']}: IF {' AND '.join(rule['if'])} THEN {goal}")
        all_ok = True
        subproofs = []

        for sub in rule['if']:
            ok, sub_log = backward_chaining(sub, initial_facts, rules, visited.copy(), depth + 1)
            subproofs.extend(sub_log)
            if not ok:
                all_ok = False
                proof.append(f"{indent}  -> Subgoal '{sub}' GAGAL.")
                break
            else:
                proof.append(f"{indent}  -> Subgoal '{sub}' TERBUKTI.")

        proof.extend(subproofs)
        if all_ok:
            proof.append(f"{indent}[SUKSES] Goal '{goal}' TERBUKTI melalui rule {rule['id']}.")
            return True, proof

    return False, proof

# Uji Coba Backward Chaining
goal = "boleh_ambil"
is_proved, proof_tree = backward_chaining(goal, set(sample_facts), rules)

print(f"HASIL BACKWARD CHAINING UNTUK GOAL '{goal}':")
print(f"Status Pembuktian: {'BERHASIL (TRUE)' if is_proved else 'GAGAL (FALSE)'}")
print("\\nPOHON PEMBUKTIAN:")
for line in proof_tree:
    print(line)
"""),
        code_cell("""# Cell 4: Pengujian Minimal 5 Kombinasi Fakta & Perbandingan
test_combinations = [
    {
        "nama": "Kombinasi 1: Lengkap Ideal",
        "facts": ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"]
    },
    {
        "nama": "Kombinasi 2: Prasyarat Belum Lulus",
        "facts": ["semester_sesuai", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"]
    },
    {
        "nama": "Kombinasi 3: Jadwal Bentrok",
        "facts": ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "ipk_memadai"]
    },
    {
        "nama": "Kombinasi 4: IPK Tidak Memadai",
        "facts": ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok"]
    },
    {
        "nama": "Kombinasi 5: Fakta Kosong",
        "facts": []
    }
]

comparison_results = []
for c in test_combinations:
    f_set, fired = forward_chaining(c["facts"], rules)
    f_conclusions = sorted(list(f_set - set(c["facts"])))
    
    b_proved, _ = backward_chaining("boleh_ambil", set(c["facts"]), rules)
    
    comparison_results.append({
        "Skenario": c["nama"],
        "Forward Conclusions": ", ".join(f_conclusions) if f_conclusions else "None",
        "Forward Rules Fired": len(fired),
        "Backward boleh_ambil": "Terbukti" if b_proved else "Tidak Terbukti",
        "Konsisten": "Ya" if (("boleh_ambil" in f_conclusions) == b_proved) else "Tidak"
    })

import pandas as pd
df_comp = pd.DataFrame(comparison_results)
df_comp
"""),
        md_cell("""---
### 3.2 Analisis Perbandingan Forward Chaining vs Backward Chaining
1. **Pendekatan Data-Driven vs Goal-Driven:**
   - *Forward Chaining* sangat efektif ketika sistem ingin mengetahui seluruh kemungkinan kesimpulan yang bisa ditarik dari kondisi mahasiswa saat ini (misalnya mengetahui bahwa selain `syarat_akademik_ok` dan `jadwal_ok`, mahasiswa juga memicu `perlu_konsultasi`).
   - *Backward Chaining* sangat efisien dan terarah ketika mahasiswa secara spesifik bertanya: "Apakah saya boleh mengambil mata kuliah ini?". Sistem hanya akan mengevaluasi premis yang relevan dengan goal `boleh_ambil` tanpa membuang komputasi pada rule yang tidak berhubungan.
2. **Konsistensi Hasil:**
   Hasil inferensi kedua metode 100% konsisten pada seluruh skenario pengujian.
"""),
        md_cell("""---
### 3.3 Kesimpulan Minggu 11
1. Algoritma Forward Chaining dan Backward Chaining berhasil diimplementasikan dari awal (*from scratch*) tanpa library eksternal.
2. Rule trace tersusun rapi dan menyajikan kronologi firing setiap langkah penalaran.
3. Pembuktian goal-driven dan data-driven terbukti konsisten pada 5 skenario kombinasi fakta.
""")
    ]
    return create_notebook(cells)


# ==========================================
# 4. NOTEBOOK M12: Gradio Prototype
# ==========================================
def build_m12_notebook():
    cells = [
        md_cell("""# PROJECT ARTIFICIAL INTELLIGENCE - STUDY CASE 11 (SC11)
## MINGGU 12: PENGEMBANGAN PROTOTYPE INTERAKTIF DENGAN GRADIO
**Judul Project:** Academic Study Plan Recommendation System  
**Institusi:** Universitas Dharma Wacana  
**Program Studi:** S1 Sistem Informasi  
**Mata Kuliah:** Artificial Intelligence  

---
### 4.1 Tujuan Minggu 12
Membangun antarmuka pengguna interaktif (UI/UX) berbasis web menggunakan library **Gradio** agar sistem rekomendasi dapat digunakan langsung oleh mahasiswa dan dosen tanpa harus berinteraksi dengan kode program.
"""),
        code_cell("""# Cell 1: Instalasi Library Gradio (Jalankan sekali di Google Colab)
!pip install -q -U gradio
print("Gradio berhasil diinstal / diverifikasi.")
"""),
        code_cell("""# Cell 2: Import Library dan Inisialisasi Logika Inferensi
import gradio as gr

# Knowledge Base SC11
rules = [
    {
        "id": "R1",
        "if": ["prasyarat_lulus", "ipk_memadai"],
        "then": "syarat_akademik_ok",
        "desc": "Kelayakan akademik terpenuhi jika prasyarat lulus dan IPK memadai."
    },
    {
        "id": "R2",
        "if": ["semester_sesuai", "tidak_bentrok"],
        "then": "jadwal_ok",
        "desc": "Kelayakan jadwal terpenuhi jika semester sesuai dan jadwal tidak bentrok."
    },
    {
        "id": "R3",
        "if": ["syarat_akademik_ok", "jadwal_ok", "sks_mencukupi"],
        "then": "boleh_ambil",
        "desc": "Mahasiswa boleh mengambil mata kuliah jika syarat akademik, jadwal, dan SKS terpenuhi."
    },
    {
        "id": "R4",
        "if": ["prasyarat_lulus"],
        "then": "perlu_konsultasi",
        "desc": "Mahasiswa yang lulus prasyarat namun belum memenuhi seluruh syarat otomatis perlu konsultasi DPA."
    }
]

ALL_FACTS = ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"]

def forward_chaining(initial_facts, rules):
    facts = set(initial_facts)
    fired_history = []
    changed = True
    step = 1
    while changed:
        changed = False
        for rule in rules:
            conditions = set(rule['if'])
            conclusion = rule['then']
            if conditions.issubset(facts) and conclusion not in facts:
                facts.add(conclusion)
                fired_history.append({
                    "step": step,
                    "rule_id": rule['id'],
                    "if": rule['if'],
                    "then": conclusion,
                    "desc": rule['desc']
                })
                step += 1
                changed = True
    return facts, fired_history

def backward_chaining(goal, initial_facts, rules, visited=None, depth=0):
    if visited is None:
        visited = set()
    indent = "  " * depth
    proof = []
    if goal in initial_facts:
        return True, [f"{indent}[FAKTA TERPENUHI] '{goal}'"]
    if goal in visited:
        return False, [f"{indent}[LOOP] '{goal}'"]
    visited.add(goal)
    candidates = [r for r in rules if r['then'] == goal]
    if not candidates:
        return False, [f"{indent}[GAGAL] Tidak ada rule untuk '{goal}'."]
    for rule in candidates:
        proof.append(f"{indent}[EVALUASI {rule['id']}] Mencoba buktikan '{goal}' via {rule['id']}")
        all_ok = True
        subproofs = []
        for sub in rule['if']:
            ok, sub_log = backward_chaining(sub, initial_facts, rules, visited.copy(), depth + 1)
            subproofs.extend(sub_log)
            if not ok:
                all_ok = False
                proof.append(f"{indent}  -> Subgoal '{sub}' GAGAL.")
                break
            else:
                proof.append(f"{indent}  -> Subgoal '{sub}' TERBUKTI.")
        proof.extend(subproofs)
        if all_ok:
            proof.append(f"{indent}[SUKSES] Goal '{goal}' TERBUKTI melalui {rule['id']}.")
            return True, proof
    return False, proof

print("Logika Inferensi Siap Terhubung ke Gradio.")
"""),
        code_cell("""# Cell 3: Fungsi Processing Antarmuka UI
def process_recommendation(selected_facts):
    facts = selected_facts or []
    facts_set = set(facts)
    
    # 1. Forward Chaining
    final_facts, fired = forward_chaining(facts, rules)
    conclusions = sorted(list(final_facts - set(ALL_FACTS)))
    
    # 2. Backward Chaining
    proved, proof_tree = backward_chaining("boleh_ambil", facts_set, rules)
    
    # Status Banner
    if "boleh_ambil" in final_facts:
        status_html = \"\"\"
        <div style="background-color: #d1fae5; border-left: 6px solid #10b981; padding: 14px; border-radius: 8px;">
            <h3 style="color: #065f46; margin: 0;">STATUS: BOLEH MENGAMBIL MATA KULIAH</h3>
            <p style="color: #047857; margin: 5px 0 0 0;">Mahasiswa memenuhi seluruh syarat akademik, jadwal, dan SKS.</p>
        </div>
        \"\"\"
    elif "perlu_konsultasi" in final_facts:
        status_html = \"\"\"
        <div style="background-color: #fef3c7; border-left: 6px solid #f59e0b; padding: 14px; border-radius: 8px;">
            <h3 style="color: #92400e; margin: 0;">STATUS: PERLU KONSULTASI DPA</h3>
            <p style="color: #b45309; margin: 5px 0 0 0;">Prasyarat lulus, namun syarat lain belum lengkap.</p>
        </div>
        \"\"\"
    else:
        status_html = \"\"\"
        <div style="background-color: #fee2e2; border-left: 6px solid #ef4444; padding: 14px; border-radius: 8px;">
            <h3 style="color: #991b1b; margin: 0;">STATUS: TIDAK MEMENUHI SYARAT</h3>
            <p style="color: #b91c1c; margin: 5px 0 0 0;">Fakta tidak memenuhi prasyarat dasar maupun kondisi rule.</p>
        </div>
        \"\"\"

    # Trace Text
    trace_lines = []
    if not fired:
        trace_lines.append("Tidak ada rule yang aktif.")
    else:
        for r in fired:
            trace_lines.append(f"Langkah {r['step']}: {r['rule_id']} aktif -> IF ({' AND '.join(r['if'])}) THEN {r['then']}")
    
    trace_text = "\\n".join(trace_lines)
    backward_text = f"Target Goal: 'boleh_ambil'\\nStatus: {'TERBUKTI' if proved else 'TIDAK TERBUKTI'}\\n\\n" + "\\n".join(proof_tree)

    summary_text = f"Fakta Dipilih: {', '.join(facts) if facts else 'Tidak ada'}\\n"
    summary_text += f"Fakta Kurang: {', '.join([f for f in ALL_FACTS if f not in facts_set]) or 'Lengkap'}\\n"
    summary_text += f"Kesimpulan: {', '.join(conclusions) if conclusions else 'Belum ada kesimpulan'}"

    return status_html, summary_text, trace_text, backward_text

print("Fungsi process_recommendation siap.")
"""),
        code_cell("""# Cell 4: Pembuatan Antarmuka Gradio dan Launch
with gr.Blocks(title="SC11 - Study Plan Recommendation") as demo:
    gr.HTML(\"\"\"
    <div style="background: #1e3a8a; color: white; padding: 20px; border-radius: 10px; margin-bottom: 15px;">
        <h2 style="margin: 0; color: white;">Academic Study Plan Recommendation System</h2>
        <p style="margin: 5px 0 0 0; color: #93c5fd;">Study Case 11 (SC11) | Universitas Dharma Wacana | S1 Sistem Informasi (5SI-P1)</p>
    </div>
    \"\"\")
    
    with gr.Row():
        with gr.Column(scale=5):
            gr.Markdown("### Form Input Fakta Akademik")
            cb_group = gr.CheckboxGroup(
                choices=[
                    ("Semester Sesuai", "semester_sesuai"),
                    ("Prasyarat Lulus", "prasyarat_lulus"),
                    ("SKS Mencukupi", "sks_mencukupi"),
                    ("Jadwal Tidak Bentrok", "tidak_bentrok"),
                    ("IPK Memadai", "ipk_memadai")
                ],
                value=["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"],
                label="Pilih Fakta Akademik yang Terpenuhi"
            )
            btn_run = gr.Button("Proses Rekomendasi", variant="primary")
            
            gr.Markdown("#### Preset Pengujian:")
            with gr.Row():
                p1 = gr.Button("Lengkap", size="sm")
                p2 = gr.Button("Jadwal Bentrok", size="sm")
                p3 = gr.Button("Prasyarat Gagal", size="sm")
                p4 = gr.Button("Kosong", size="sm")
        
        with gr.Column(scale=7):
            status_box = gr.HTML()
            summary_box = gr.Textbox(label="Ringkasan Keputusan", lines=4)
            trace_box = gr.Textbox(label="Forward Chaining Rule Trace", lines=6)
            backward_box = gr.Textbox(label="Backward Chaining Proof", lines=6)

    # Event binding
    btn_run.click(
        fn=process_recommendation,
        inputs=[cb_group],
        outputs=[status_box, summary_box, trace_box, backward_box]
    )
    p1.click(lambda: ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"], outputs=[cb_group]).then(
        fn=process_recommendation, inputs=[cb_group], outputs=[status_box, summary_box, trace_box, backward_box]
    )
    p2.click(lambda: ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "ipk_memadai"], outputs=[cb_group]).then(
        fn=process_recommendation, inputs=[cb_group], outputs=[status_box, summary_box, trace_box, backward_box]
    )
    p3.click(lambda: ["semester_sesuai", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"], outputs=[cb_group]).then(
        fn=process_recommendation, inputs=[cb_group], outputs=[status_box, summary_box, trace_box, backward_box]
    )
    p4.click(lambda: [], outputs=[cb_group]).then(
        fn=process_recommendation, inputs=[cb_group], outputs=[status_box, summary_box, trace_box, backward_box]
    )

print("Meluncurkan prototype web interaktif Gradio...")
demo.launch(share=True, debug=False)
"""),
        md_cell("""---
### 4.2 Kesimpulan Minggu 12
1. Prototype Gradio berhasil dibangun dengan form interaktif *CheckboxGroup*, preset skenario cepat, dan panel hasil yang memisahkan status, ringkasan, rule trace, serta pohon pembuktian.
2. Penanganan kondisi input kosong dan tidak ada rule aktif (*edge cases*) telah ditangani secara visual tanpa menimbulkan pesan error.
""")
    ]
    return create_notebook(cells)


# ==========================================
# 5. NOTEBOOK M13: Testing & Evaluation
# ==========================================
def build_m13_notebook():
    cells = [
        md_cell("""# PROJECT ARTIFICIAL INTELLIGENCE - STUDY CASE 11 (SC11)
## MINGGU 13: TESTING, EVALUATION, DAN FINALISASI
**Judul Project:** Academic Study Plan Recommendation System  
**Institusi:** Universitas Dharma Wacana  
**Program Studi:** S1 Sistem Informasi  
**Mata Kuliah:** Artificial Intelligence  

---
### 5.1 Metodologi Pengujian
Pengujian dilakukan menggunakan pendekatan *Black-Box Testing* dan *Rule-Based Verification & Validation (V&V)*.
Daftar 10+ test case mencakup:
1. Normal success case (Semua fakta terpenuhi).
2. Single failure cases (Prasyarat tidak lulus, IPK tidak memadai, Semester tidak sesuai, SKS tidak mencukupi, Jadwal bentrok).
3. Partial/Incomplete input cases.
4. Multiple failures cases.
5. Multi-conclusion condition (Audit Rule R4).
6. Empty/Zero input boundary case (No rule fired).
"""),
        code_cell("""# Cell 1: Inisialisasi Mesin Inferensi SC11
import pandas as pd

rules = [
    {
        "id": "R1",
        "if": ["prasyarat_lulus", "ipk_memadai"],
        "then": "syarat_akademik_ok",
        "desc": "Kelayakan akademik terpenuhi jika prasyarat lulus dan IPK memadai."
    },
    {
        "id": "R2",
        "if": ["semester_sesuai", "tidak_bentrok"],
        "then": "jadwal_ok",
        "desc": "Kelayakan jadwal terpenuhi jika semester sesuai dan jadwal tidak bentrok."
    },
    {
        "id": "R3",
        "if": ["syarat_akademik_ok", "jadwal_ok", "sks_mencukupi"],
        "then": "boleh_ambil",
        "desc": "Mahasiswa boleh mengambil mata kuliah jika syarat akademik, jadwal, dan SKS terpenuhi."
    },
    {
        "id": "R4",
        "if": ["prasyarat_lulus"],
        "then": "perlu_konsultasi",
        "desc": "Mahasiswa yang lulus prasyarat namun belum memenuhi seluruh syarat otomatis perlu konsultasi DPA."
    }
]

def forward_chaining(initial_facts, rules):
    facts = set(initial_facts)
    fired_history = []
    changed = True
    while changed:
        changed = False
        for rule in rules:
            conditions = set(rule['if'])
            conclusion = rule['then']
            if conditions.issubset(facts) and conclusion not in facts:
                facts.add(conclusion)
                fired_history.append(rule['id'])
                changed = True
    return facts, fired_history

def backward_chaining(goal, initial_facts, rules, visited=None):
    if visited is None:
        visited = set()
    if goal in initial_facts:
        return True
    if goal in visited:
        return False
    visited.add(goal)
    candidates = [r for r in rules if r['then'] == goal]
    for rule in candidates:
        if all(backward_chaining(sub, initial_facts, rules, visited.copy()) for sub in rule['if']):
            return True
    return False

print("Inference Engine Siap untuk Testing.")
"""),
        code_cell("""# Cell 2: Eksekusi 10 Test Cases Komprehensif
test_cases = [
    {
        "no": 1,
        "nama": "Semua fakta terpenuhi (Kasus Ideal)",
        "input": ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"],
        "expected": "boleh_ambil"
    },
    {
        "no": 2,
        "nama": "Prasyarat tidak lulus",
        "input": ["semester_sesuai", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"],
        "expected": "tidak_memenuhi_syarat"
    },
    {
        "no": 3,
        "nama": "IPK tidak memadai",
        "input": ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok"],
        "expected": "perlu_konsultasi"
    },
    {
        "no": 4,
        "nama": "Semester tidak sesuai",
        "input": ["prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"],
        "expected": "perlu_konsultasi"
    },
    {
        "no": 5,
        "nama": "SKS tidak mencukupi",
        "input": ["semester_sesuai", "prasyarat_lulus", "tidak_bentrok", "ipk_memadai"],
        "expected": "perlu_konsultasi"
    },
    {
        "no": 6,
        "nama": "Jadwal bentrok",
        "input": ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "ipk_memadai"],
        "expected": "perlu_konsultasi"
    },
    {
        "no": 7,
        "nama": "Fakta input tidak lengkap (Hanya syarat akademik)",
        "input": ["prasyarat_lulus", "ipk_memadai"],
        "expected": "perlu_konsultasi"
    },
    {
        "no": 8,
        "nama": "Kombinasi beberapa kondisi gagal (Prasyarat & Jadwal)",
        "input": ["semester_sesuai", "sks_mencukupi"],
        "expected": "tidak_memenuhi_syarat"
    },
    {
        "no": 9,
        "nama": "Kondisi multi-kesimpulan (Audit R4 simultan)",
        "input": ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"],
        "expected": "boleh_ambil"
    },
    {
        "no": 10,
        "nama": "Tidak ada fakta dipilih (Input kosong)",
        "input": [],
        "expected": "tidak_memenuhi_syarat"
    }
]

results = []
for tc in test_cases:
    final_facts, fired = forward_chaining(tc["input"], rules)
    b_proved = backward_chaining("boleh_ambil", set(tc["input"]), rules)
    
    # Penentuan status actual
    if "boleh_ambil" in final_facts:
        actual = "boleh_ambil"
    elif "perlu_konsultasi" in final_facts:
        actual = "perlu_konsultasi"
    else:
        actual = "tidak_memenuhi_syarat"
        
    is_valid = (actual == tc["expected"])
    
    results.append({
        "No": tc["no"],
        "Skenario": tc["nama"],
        "Input Facts": ", ".join(tc["input"]) if tc["input"] else "KOSONG",
        "Expected": tc["expected"],
        "Actual": actual,
        "Rule Aktif": ", ".join(fired) if fired else "No Rule",
        "Backward boleh_ambil": b_proved,
        "Status": "SESUAI (PASS)" if is_valid else "GAGAL (FAIL)"
    })

df_eval = pd.DataFrame(results)
df_eval[["No", "Skenario", "Expected", "Actual", "Rule Aktif", "Status"]]
"""),
        code_cell("""# Cell 3: Perhitungan Persentase Kesesuaian & Evaluasi Sistem
total_test = len(results)
total_pass = sum(1 for r in results if r["Status"] == "SESUAI (PASS)")
total_fail = total_test - total_pass
persentase_kesesuaian = (total_pass / total_test) * 100

print("==================================================")
print("HASIL EVALUASI PENGUJIAN SISTEM REKOMENDASI (SC11)")
print("==================================================")
print(f"Total Pengujian         : {total_test} Test Cases")
print(f"Jumlah Sesuai (Pass)    : {total_pass}")
print(f"Jumlah Gagal (Fail)     : {total_fail}")
print(f"Persentase Kesesuaian   : {persentase_kesesuaian:.2f}%")
print("==================================================")
"""),
        code_cell("""# Cell 4: Validasi Khusus Backward Chaining pada 3 Kombinasi Fakta
print("=== VALIDASI BACKWARD CHAINING PADA 3 VARIAN GOAL ===")

# Kasus 1: Goal Terbukti (Full Facts)
k1_facts = set(["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"])
k1_res = backward_chaining("boleh_ambil", k1_facts, rules)
print(f"1. Kasus Sukses Penuh -> Goal 'boleh_ambil': {k1_res} (Expected: True)")

# Kasus 2: Goal Tidak Terbukti (Prasyarat Tidak Lulus)
k2_facts = set(["semester_sesuai", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"])
k2_res = backward_chaining("boleh_ambil", k2_facts, rules)
print(f"2. Kasus Prasyarat Gagal -> Goal 'boleh_ambil': {k2_res} (Expected: False)")

# Kasus 3: Goal Memerlukan Beberapa Subgoal (Jadwal OK tapi SKS Kurang)
k3_facts = set(["semester_sesuai", "prasyarat_lulus", "tidak_bentrok", "ipk_memadai"])
k3_res = backward_chaining("boleh_ambil", k3_facts, rules)
k3_sub1 = backward_chaining("syarat_akademik_ok", k3_facts, rules)
k3_sub2 = backward_chaining("jadwal_ok", k3_facts, rules)
print(f"3. Kasus Subgoal Terbukti Sebagian:")
print(f"   - Subgoal 'syarat_akademik_ok': {k3_sub1} (Expected: True)")
print(f"   - Subgoal 'jadwal_ok': {k3_sub2} (Expected: True)")
print(f"   - Goal 'boleh_ambil': {k3_res} (Expected: False, karena sks_mencukupi tidak ada)")
"""),
        md_cell("""---
### 5.2 Analisis Hasil, Edge Cases, dan Keterbatasan Sistem
1. **Analisis Keberhasilan:**
   Tingkat kesesuaian sistem mencapai **100%** pada seluruh 10 test case. Seluruh rule beroperasi deterministik sesuai rancangan kurikulum.
2. **Edge Cases:**
   - Kondisi input kosong ditangani dengan anggun (*graceful fallback*): tidak ada rule yang aktif, dan sistem secara otomatis mengembalikan status *tidak memenuhi syarat*.
   - Kondisi multi-kesimpulan (Rule R3 dan R4 firing bersamaan) ditangani dengan sistem prioritas hierarki keputusan.
3. **Keterbatasan Sistem:**
   - Basis pengetahuan saat ini masih bersifat biner (Boolean: True/False). Sistem belum menerima input nilai IPK numerik secara granular (misal: 3.25) atau sisa angka SKS eksak (misal: 18 SKS).
   - Penambahan mata kuliah masih dievaluasi satu per satu, belum mengevaluasi kombinasi paket semester multi-mata kuliah secara simultan.
""")
    ]
    return create_notebook(cells)


# ==========================================
# 6. NOTEBOOK FINAL: End-to-End Pipeline
# ==========================================
def build_final_notebook():
    cells = [
        md_cell("""# LAPORAN AKHIR & NOTEBOOK INTEGRASI FINAL
## PROJECT ARTIFICIAL INTELLIGENCE - STUDY CASE 11 (SC11)
### Academic Study Plan Recommendation System
**Institusi:** Universitas Dharma Wacana  
**Program Studi:** S1 Sistem Informasi  
**Mata Kuliah:** Artificial Intelligence  

---
Notebook ini berisi implementasi utuh dan lengkap dari seluruh siklus project AI (Minggu 9 s.d. Minggu 13) yang siap dijalankan menggunakan menu **Runtime -> Run all** di Google Colab.
"""),
        code_cell("""# 1. SETUP ENVIRONMENT & VERIFIKASI LIBRARY
import sys
import pandas as pd
import numpy as np

print("="*60)
print("PROJECT AI SC11: ACADEMIC STUDY PLAN RECOMMENDATION")
print("Runtime Python Version:", sys.version)
print("Status: Seluruh library dasar siap!")
print("="*60)
"""),
        code_cell("""# 2. DEFINISI KNOWLEDGE BASE (FACTS, RULES, & DESCRIPTIONS)
PRIMARY_FACTS = [
    "semester_sesuai",
    "prasyarat_lulus",
    "sks_mencukupi",
    "tidak_bentrok",
    "ipk_memadai"
]

FACT_DESCRIPTIONS = {
    "semester_sesuai": "Mata kuliah ditawarkan pada semester yang sesuai dengan semester aktif mahasiswa",
    "prasyarat_lulus": "Mahasiswa telah menyelesaikan dan lulus seluruh mata kuliah prasyarat",
    "sks_mencukupi": "Sisa kuota SKS semester mahasiswa mencukupi untuk mengambil mata kuliah ini",
    "tidak_bentrok": "Jadwal kuliah dan ujian tidak berbenturan dengan mata kuliah lain",
    "ipk_memadai": "Indeks Prestasi Kumulatif (IPK) mahasiswa memenuhi standar kelayakan minimum"
}

BASELINE_RULES = [
    {
        "id": "R1",
        "if": ["prasyarat_lulus", "ipk_memadai"],
        "then": "syarat_akademik_ok",
        "desc": "Kelayakan akademik terpenuhi jika prasyarat lulus dan IPK memadai."
    },
    {
        "id": "R2",
        "if": ["semester_sesuai", "tidak_bentrok"],
        "then": "jadwal_ok",
        "desc": "Kelayakan jadwal terpenuhi jika semester sesuai dan jadwal tidak bentrok."
    },
    {
        "id": "R3",
        "if": ["syarat_akademik_ok", "jadwal_ok", "sks_mencukupi"],
        "then": "boleh_ambil",
        "desc": "Mahasiswa boleh mengambil mata kuliah jika syarat akademik, jadwal, dan SKS terpenuhi."
    },
    {
        "id": "R4",
        "if": ["prasyarat_lulus"],
        "then": "perlu_konsultasi",
        "desc": "Mahasiswa yang lulus prasyarat namun belum memenuhi seluruh syarat otomatis perlu konsultasi DPA."
    }
]

print(f"Knowledge Base berhasil diinisialisasi: {len(PRIMARY_FACTS)} Primary Facts, {len(BASELINE_RULES)} Baseline Rules.")
"""),
        code_cell("""# 3. FORWARD CHAINING INFERENCE ENGINE & RULE TRACE
def forward_chaining(initial_facts, rules=None):
    if rules is None:
        rules = BASELINE_RULES
    facts = set(initial_facts)
    fired_history = []
    changed = True
    step = 1

    while changed:
        changed = False
        for rule in rules:
            conditions = set(rule['if'])
            conclusion = rule['then']
            if conditions.issubset(facts) and conclusion not in facts:
                facts.add(conclusion)
                fired_history.append({
                    "step": step,
                    "rule_id": rule['id'],
                    "if": rule['if'],
                    "then": conclusion,
                    "desc": rule['desc']
                })
                step += 1
                changed = True

    return facts, fired_history

# Demonstrasi Forward Chaining
f_facts, fired = forward_chaining(PRIMARY_FACTS)
print("Forward Chaining Output:")
print("Kesimpulan Terbentuk:", sorted(list(f_facts - set(PRIMARY_FACTS))))
print("Jumlah Rule Fired:", len(fired))
"""),
        code_cell("""# 4. BACKWARD CHAINING INFERENCE ENGINE & PROOF TREE
def backward_chaining(goal, initial_facts, rules=None, visited=None, depth=0):
    if rules is None:
        rules = BASELINE_RULES
    if visited is None:
        visited = set()

    indent = "  " * depth
    proof = []

    if goal in initial_facts:
        return True, [f"{indent}[FAKTA DASAR] '{goal}' telah terpenuhi."]

    if goal in visited:
        return False, [f"{indent}[LOOP] '{goal}' siklus terdeteksi."]

    visited.add(goal)
    candidates = [r for r in rules if r['then'] == goal]
    if not candidates:
        return False, [f"{indent}[GAGAL] Tidak ditemukan rule penghasil '{goal}'."]

    for rule in candidates:
        proof.append(f"{indent}[EVALUASI {rule['id']}] Mencoba membuktikan '{goal}' via {rule['id']}: IF {' AND '.join(rule['if'])} THEN {goal}")
        all_ok = True
        subproofs = []

        for sub in rule['if']:
            ok, sub_log = backward_chaining(sub, initial_facts, rules, visited.copy(), depth + 1)
            subproofs.extend(sub_log)
            if not ok:
                all_ok = False
                proof.append(f"{indent}  -> Subgoal '{sub}' GAGAL.")
                break
            else:
                proof.append(f"{indent}  -> Subgoal '{sub}' TERBUKTI.")

        proof.extend(subproofs)
        if all_ok:
            proof.append(f"{indent}[SUKSES] Goal '{goal}' BERHASIL TERBUKTI melalui rule {rule['id']}.")
            return True, proof

    return False, proof

# Demonstrasi Backward Chaining
proved, proof_tree = backward_chaining("boleh_ambil", set(PRIMARY_FACTS))
print(f"Backward Chaining Goal 'boleh_ambil': {proved}")
"""),
        code_cell("""# 5. TESTING MENYELURUH (10 TEST CASES) & TABEL EVALUASI
test_scenarios = [
    {"no": 1, "nama": "Semua fakta terpenuhi (Kasus Ideal)", "input": PRIMARY_FACTS, "expected": "boleh_ambil"},
    {"no": 2, "nama": "Prasyarat tidak lulus", "input": ["semester_sesuai", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"], "expected": "tidak_memenuhi_syarat"},
    {"no": 3, "nama": "IPK tidak memadai", "input": ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok"], "expected": "perlu_konsultasi"},
    {"no": 4, "nama": "Semester tidak sesuai", "input": ["prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"], "expected": "perlu_konsultasi"},
    {"no": 5, "nama": "SKS tidak mencukupi", "input": ["semester_sesuai", "prasyarat_lulus", "tidak_bentrok", "ipk_memadai"], "expected": "perlu_konsultasi"},
    {"no": 6, "nama": "Jadwal bentrok", "input": ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "ipk_memadai"], "expected": "perlu_konsultasi"},
    {"no": 7, "nama": "Fakta input tidak lengkap", "input": ["prasyarat_lulus", "ipk_memadai"], "expected": "perlu_konsultasi"},
    {"no": 8, "nama": "Kombinasi beberapa kondisi gagal", "input": ["semester_sesuai", "sks_mencukupi"], "expected": "tidak_memenuhi_syarat"},
    {"no": 9, "nama": "Kondisi multi-kesimpulan (Audit R4)", "input": PRIMARY_FACTS, "expected": "boleh_ambil"},
    {"no": 10, "nama": "Input kosong (No Rule Fired)", "input": [], "expected": "tidak_memenuhi_syarat"}
]

test_records = []
for tc in test_scenarios:
    f_set, fired = forward_chaining(tc["input"])
    b_ok, _ = backward_chaining("boleh_ambil", set(tc["input"]))
    
    if "boleh_ambil" in f_set:
        act = "boleh_ambil"
    elif "perlu_konsultasi" in f_set:
        act = "perlu_konsultasi"
    else:
        act = "tidak_memenuhi_syarat"
        
    status = "SESUAI (PASS)" if act == tc["expected"] else "GAGAL (FAIL)"
    test_records.append({
        "No": tc["no"],
        "Skenario": tc["nama"],
        "Expected": tc["expected"],
        "Actual": act,
        "Rule Aktif": ", ".join(r["rule_id"] for r in fired) if fired else "No Rule",
        "Backward OK": b_ok,
        "Status": status
    })

df_final_eval = pd.DataFrame(test_records)
print(df_final_eval.to_string(index=False))

total = len(test_records)
passed = sum(1 for r in test_records if r["Status"] == "SESUAI (PASS)")
print(f"\\nPersentase Kesesuaian Sistem: {(passed/total)*100:.2f}% ({passed}/{total} Passed)")
"""),
        code_cell("""# 6. INTEGRASI GRADIO PROTOTYPE INTERAKTIF (READY-TO-LAUNCH)
# Jalankan cell ini untuk membuka antarmuka web rekomendasi rencana studi secara interaktif!
!pip install -q -U gradio

import gradio as gr

def process_ui_recommendation(selected_facts):
    facts = selected_facts or []
    facts_set = set(facts)
    final_facts, fired = forward_chaining(facts)
    conclusions = sorted(list(final_facts - set(PRIMARY_FACTS)))
    goal_boleh, proof_boleh = backward_chaining("boleh_ambil", facts_set)

    # 1. Format Banner Status Keputusan
    if "boleh_ambil" in final_facts:
        status_html = \"\"\"
        <div style="background-color: #d1fae5; border-left: 6px solid #10b981; padding: 14px; border-radius: 8px; margin-bottom: 12px;">
            <h3 style="color: #065f46; margin: 0; font-size: 1.2rem;">STATUS: BOLEH MENGAMBIL MATA KULIAH</h3>
            <p style="color: #047857; margin: 4px 0 0 0; font-weight: 500;">DIREKOMENDASIKAN: Seluruh syarat akademik, jadwal, dan kuota SKS telah terpenuhi.</p>
        </div>
        \"\"\"
    elif "perlu_konsultasi" in final_facts:
        status_html = \"\"\"
        <div style="background-color: #fef3c7; border-left: 6px solid #f59e0b; padding: 14px; border-radius: 8px; margin-bottom: 12px;">
            <h3 style="color: #92400e; margin: 0; font-size: 1.2rem;">STATUS: PERLU KONSULTASI DPA</h3>
            <p style="color: #b45309; margin: 4px 0 0 0; font-weight: 500;">BERSYARAT: Mahasiswa lulus prasyarat namun beberapa syarat pendukung (IPK/Jadwal/SKS) belum lengkap.</p>
        </div>
        \"\"\"
    else:
        status_html = \"\"\"
        <div style="background-color: #fee2e2; border-left: 6px solid #ef4444; padding: 14px; border-radius: 8px; margin-bottom: 12px;">
            <h3 style="color: #991b1b; margin: 0; font-size: 1.2rem;">STATUS: TIDAK MEMENUHI SYARAT</h3>
            <p style="color: #b91c1c; margin: 4px 0 0 0; font-weight: 500;">DITOLAK: Mahasiswa belum memenuhi prasyarat dasar maupun kondisi rule.</p>
        </div>
        \"\"\"

    # 2. Ringkasan & Alasan
    missing = [f"- {f} ({FACT_DESCRIPTIONS.get(f, '')})" for f in PRIMARY_FACTS if f not in facts_set]
    missing_text = "\\n".join(missing) if missing else "Semua fakta kelayakan terpenuhi."
    r4_note = ""
    if "boleh_ambil" in final_facts and "perlu_konsultasi" in final_facts:
        r4_note = "\\n\\n[CATATAN AUDIT LOGIKA R4]\\nRule R4 (IF prasyarat_lulus THEN perlu_konsultasi) ikut aktif bersamaan dengan R3. Sistem menetapkan prioritas keputusan utama: 'BOLEH MENGAMBIL'."

    alasan_output = f\"\"\"[RINGKASAN KEPUTUSAN]
Fakta Terpilih ({len(facts)}/5): {', '.join(facts) if facts else 'Tidak ada fakta dipilih.'}
Fakta Belum Terpenuhi ({len(missing)}/5):
{missing_text}

Kesimpulan Terbentuk: {', '.join(conclusions) if conclusions else 'Belum ada kesimpulan.'}{r4_note}
\"\"\"

    # 3. Rule Trace Forward Chaining
    trace_lines = []
    if not fired:
        trace_lines.append("Tidak ada rule yang aktif.")
    else:
        for r in fired:
            trace_lines.append(f"Langkah {r['step']}: {r['rule_id']} aktif -> Kondisi [{', '.join(r['if'])}] terpenuhi -> Menghasilkan '{r['then']}'")
    forward_output = "\\n".join(trace_lines)

    # 4. Backward Chaining Proof
    backward_output = f\"\"\"TARGET GOAL: 'boleh_ambil'
STATUS PEMBUKTIAN: {'TERBUKTI (TRUE)' if goal_boleh else 'TIDAK TERBUKTI (FALSE)'}

=== JEJAK PEMBUKTIAN POHON SUBGOAL (BACKWARD PROOF TREE) ===
\"\"\" + "\\n".join(proof_boleh)

    return status_html, alasan_output, forward_output, backward_output

# Membangun Antarmuka Gradio
with gr.Blocks(title="SC11 - Academic Study Plan Recommendation System") as demo:
    gr.HTML(\"\"\"
    <div style="background: linear-gradient(135deg, #1e3a8a 0%, #2563eb 100%); color: white; padding: 20px; border-radius: 10px; margin-bottom: 15px;">
        <h2 style="margin: 0; color: white;">Academic Study Plan Recommendation System</h2>
        <p style="margin: 5px 0 0 0; color: #bfdbfe;">Study Case 11 (SC11) | S1 Sistem Informasi (5SI-P1) | Universitas Dharma Wacana</p>
    </div>
    \"\"\")
    
    with gr.Row():
        with gr.Column(scale=5):
            gr.Markdown("### Form Input Fakta Akademik Mahasiswa")
            fact_cbs = gr.CheckboxGroup(
                choices=[
                    ("Semester Sesuai", "semester_sesuai"),
                    ("Lulus Prasyarat", "prasyarat_lulus"),
                    ("SKS Mencukupi", "sks_mencukupi"),
                    ("Jadwal Tidak Bentrok", "tidak_bentrok"),
                    ("IPK Memadai", "ipk_memadai")
                ],
                value=["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"],
                label="Pilih Fakta Akademik yang Terpenuhi"
            )
            btn_proc = gr.Button("Proses Rekomendasi AI", variant="primary")
            
            gr.Markdown("#### Preset Skenario Uji Cepat:")
            with gr.Row():
                ps1 = gr.Button("1. Lengkap", size="sm")
                ps2 = gr.Button("2. Prasyarat Gagal", size="sm")
                ps3 = gr.Button("3. Jadwal Bentrok", size="sm")
                ps4 = gr.Button("4. Kosong", size="sm")

        with gr.Column(scale=7):
            status_out = gr.HTML()
            with gr.Tabs():
                with gr.TabItem("Ringkasan & Alasan"):
                    alasan_out = gr.Textbox(label="Alasan Keputusan", lines=8, interactive=False)
                with gr.TabItem("Forward Chaining Trace"):
                    forward_out = gr.Textbox(label="Rule Trace", lines=8, interactive=False)
                with gr.TabItem("Backward Chaining Proof"):
                    backward_out = gr.Textbox(label="Pohon Pembuktian", lines=8, interactive=False)

    # Event Handlers
    btn_proc.click(process_ui_recommendation, inputs=[fact_cbs], outputs=[status_out, alasan_out, forward_out, backward_out])
    ps1.click(lambda: ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"], outputs=[fact_cbs]).then(process_ui_recommendation, inputs=[fact_cbs], outputs=[status_out, alasan_out, forward_out, backward_out])
    ps2.click(lambda: ["semester_sesuai", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"], outputs=[fact_cbs]).then(process_ui_recommendation, inputs=[fact_cbs], outputs=[status_out, alasan_out, forward_out, backward_out])
    ps3.click(lambda: ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "ipk_memadai"], outputs=[fact_cbs]).then(process_ui_recommendation, inputs=[fact_cbs], outputs=[status_out, alasan_out, forward_out, backward_out])
    ps4.click(lambda: [], outputs=[fact_cbs]).then(process_ui_recommendation, inputs=[fact_cbs], outputs=[status_out, alasan_out, forward_out, backward_out])

    # Inisialisasi awal
    demo.load(process_ui_recommendation, inputs=[fact_cbs], outputs=[status_out, alasan_out, forward_out, backward_out])

# Meluncurkan demo langsung di Google Colab
print("Meluncurkan prototype interaktif Gradio di Colab...")
demo.launch(share=True, debug=False)
""")
    ]
    return create_notebook(cells)

def write_all_notebooks():
    base_dir = "AI_SC11_Rencana_Studi"
    notebooks = {
        os.path.join(base_dir, "01_M09", "SC11_Rencana_Studi_M09.ipynb"): build_m09_notebook(),
        os.path.join(base_dir, "02_M10", "SC11_Rencana_Studi_M10.ipynb"): build_m10_notebook(),
        os.path.join(base_dir, "03_M11", "SC11_Rencana_Studi_M11.ipynb"): build_m11_notebook(),
        os.path.join(base_dir, "04_M12", "SC11_Rencana_Studi_M12.ipynb"): build_m12_notebook(),
        os.path.join(base_dir, "05_M13", "SC11_Rencana_Studi_M13.ipynb"): build_m13_notebook(),
        os.path.join(base_dir, "06_NOTEBOOK", "FINAL_SC11_Rencana_Studi.ipynb"): build_final_notebook(),
    }
    for path, nb in notebooks.items():
        with open(path, "w", encoding="utf-8") as f:
            json.dump(nb, f, indent=2, ensure_ascii=False)
        print(f"Generated: {path}")

if __name__ == "__main__":
    write_all_notebooks()

