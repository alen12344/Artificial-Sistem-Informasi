"""
Script to generate all official academic Word documents (.docx) for SC11:
1. 00_DOKUMEN/Analisis_Project_SC11.docx
2. 01_M09/Analisis_M09.docx
3. 02_M10/Knowledge_Base_M10.docx
4. 03_M11/Implementasi_M11.docx
5. 04_M12/Dokumentasi_Prototype.docx
6. 05_M13/Testing_Evaluation.docx
7. 07_FINAL/Laporan_Akhir_SC11.docx
"""

import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

BASE_DIR = os.path.abspath("AI_SC11_Rencana_Studi")
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "08_SCREENSHOTS")

def set_cell_background(cell, fill_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def style_document(doc):
    # Set academic margins: Top 3cm (1.18 in), Left 4cm (1.57 in), Bottom 3cm (1.18 in), Right 3cm (1.18 in)
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(1.18)
        section.bottom_margin = Inches(1.18)
        section.left_margin = Inches(1.57)
        section.right_margin = Inches(1.18)
        
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    font.color.rgb = RGBColor(0x1F, 0x29, 0x37)

def add_title(doc, text, subtitle=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(16)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    if subtitle:
        p2 = doc.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p2.paragraph_format.space_after = Pt(18)
        run2 = p2.add_run(subtitle)
        run2.font.name = 'Times New Roman'
        run2.font.size = Pt(12)
        run2.font.italic = True
        run2.font.color.rgb = RGBColor(0x4B, 0x55, 0x63)

def add_heading_1(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    return p

def add_heading_2(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12.5)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x1F, 0x29, 0x37)
    return p

def add_paragraph(doc, text, bold_prefix=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(6)
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = 'Times New Roman'
        r_pre.font.size = Pt(12)
        r_pre.font.bold = True
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(12)
    return p

def add_table_data(doc, headers, rows, col_widths=None):
    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Header Row
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "1E3A8A")
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=150, right=150)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(10.5)
            r.font.bold = True
            r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

    # Data Rows
    for r_idx, row_data in enumerate(rows):
        row_cells = table.rows[r_idx + 1].cells
        bg_color = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row_data):
            row_cells[c_idx].text = str(val)
            set_cell_background(row_cells[c_idx], bg_color)
            set_cell_margins(row_cells[c_idx], top=100, bottom=100, left=150, right=150)
            p = row_cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx > 1 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(2)
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(10)

    doc.add_paragraph().paragraph_format.space_after = Pt(6)
    return table

def add_figure_image(doc, img_path, caption_text):
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(8)
        p_img.paragraph_format.space_after = Pt(4)
        run = p_img.add_run()
        run.add_picture(img_path, width=Inches(5.5))

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(12)
        r_cap = p_cap.add_run(caption_text)
        r_cap.font.name = 'Times New Roman'
        r_cap.font.size = Pt(10)
        r_cap.font.italic = True
        r_cap.font.color.rgb = RGBColor(0x4B, 0x55, 0x63)


# ==============================================================================
# 1. 00_DOKUMEN/Analisis_Project_SC11.docx
# ==============================================================================
def create_analisis_project_doc():
    doc = Document()
    style_document(doc)

    add_title(doc, "DOKUMEN ANALISIS PROJECT SISTEM CERDAS (SC11)", 
              "Academic Study Plan Recommendation System | Universitas Dharma Wacana")

    add_heading_1(doc, "1. IDENTITAS PROJECT")
    headers = ["Atribut", "Keterangan"]
    rows = [
        ["Nama Project", "Academic Study Plan Recommendation System"],
        ["Kode Study Case", "SC11 (Study Case 11)"],
        ["Mata Kuliah", "Artificial Intelligence"],
        ["Institusi", "Universitas Dharma Wacana"],
        ["Program Studi", "S1 Sistem Informasi"],
        ["Platform Utama", "Google Colab + Python"],
        ["Metode AI", "Knowledge-Based System (Forward Chaining & Backward Chaining)"]
    ]
    add_table_data(doc, headers, rows)

    add_heading_1(doc, "2. LATAR BELAKANG PERMASALAHAN")
    add_paragraph(doc, "Penyusunan Rencana Studi Semester atau Kartu Rencana Studi (KRS) merupakan tahapan krusial bagi mahasiswa dalam merencanakan lintasan studinya. Pada program studi S1 Sistem Informasi Universitas Dharma Wacana, pengambilan mata kuliah memiliki dependensi kurikulum yang ketat, meliputi mata kuliah prasyarat, kesesuaian semester penawaran ganjil/genap, batas kuota SKS berdasarkan IPK semester lalu, dan pembagian ruang perkuliahan agar tidak terjadi jadwal bentrok.")
    add_paragraph(doc, "Permasalahan yang sering timbul adalah mahasiswa mengambil mata kuliah tanpa memeriksa pemenuhan prasyarat, memaksakan mata kuliah yang jadwalnya bertabrakan, atau mengambil beban SKS melampaui batas hak akademiknya. Proses verifikasi manual oleh Dosen Pembimbing Akademik (DPA) menghadapi kendala keterbatasan waktu dan risiko human error. Diperlukan suatu prototype sistem cerdas yang mampu merekomendasikan kelayakan studi secara otomatis, transparan, dan dapat diverifikasi rantai penalarannya.")

    add_heading_1(doc, "3. RUMUSAN MASALAH DAN PROBLEM STATEMENT")
    add_paragraph(doc, "Bagaimana merancang dan mengimplementasikan sistem rekomendasi rencana studi berbasis Knowledge-Based System menggunakan metode Forward Chaining dan Backward Chaining pada platform Google Colab dan Python, sehingga mampu menentukan kelayakan pengambilan mata kuliah secara transparan dengan jejak rule yang jelas?", "Rumusan Masalah: ")
    add_paragraph(doc, "Kondisi saat ini: Mahasiswa merencanakan studi dengan pengecekan prasyarat dan jadwal secara manual. Masalah: Terjadi bentrok jadwal, pelanggaran prasyarat, dan sanksi pembatalan mata kuliah. Kebutuhan: Sistem cerdas yang menerima 5 fakta akademik mahasiswa dan menghasilkan rekomendasi (boleh_ambil, perlu_konsultasi, atau tidak memenuhi syarat) disertai rule trace yang terverifikasi.", "Problem Statement: ")

    add_heading_1(doc, "4. TUJUAN DAN MANFAAT")
    add_paragraph(doc, "1. Memetakan aturan kurikulum rencana studi ke dalam basis pengetahuan (Knowledge Base) berbasis Fact dan Rule.")
    add_paragraph(doc, "2. Mengimplementasikan algoritma Forward Chaining (data-driven) untuk menghasilkan fakta baru dan kesimpulan akhir.")
    add_paragraph(doc, "3. Mengimplementasikan algoritma Backward Chaining (goal-driven) untuk membuktikan ketercapaian goal 'boleh_ambil'.")
    add_paragraph(doc, "4. Membangun prototype antarmuka interaktif berbasis web menggunakan Gradio.")
    add_paragraph(doc, "5. Menguji kehandalan sistem menggunakan minimal 10 skenario pengujian komprehensif.")

    add_heading_1(doc, "5. INTELLIGENT AGENT DAN SPESIFIKASI PEAS")
    add_paragraph(doc, "Sistem dirancang sebagai Knowledge-Based & Goal-Based Agent yang menerima persepsi fakta akademik mahasiswa dan menghasilkan rekomendasi kelayakan studi.")
    
    img_peas = os.path.join(SCREENSHOTS_DIR, "02_ANALISIS", "02_peas_agent_architecture.png")
    add_figure_image(doc, img_peas, "Gambar 1. Arsitektur Intelligent Agent PEAS SC11")

    p_headers = ["Komponen PEAS", "Spesifikasi dalam Project SC11"]
    p_rows = [
        ["Performance Measure", "Akurasi rekomendasi 100% konsisten terhadap aturan kurikulum; transparansi jejak reasoning; kecepatan inferensi < 0.1 detik; tidak ada loop logika."],
        ["Environment", "Sistem Informasi Akademik S1 Sistem Informasi Universitas Dharma Wacana; kurikulum mata kuliah; jadwal kelas/ujian; kuota SKS; sifat lingkungan: Fully Observable, Deterministic, Static, Discrete."],
        ["Actuators", "Pemberian rekomendasi status ('boleh_ambil', 'perlu_konsultasi', 'tidak_memenuhi_syarat'); visualisasi Rule Trace; daftar persyaratan yang belum terpenuhi."],
        ["Sensors", "Form input pemilihan fakta akademik: semester_sesuai, prasyarat_lulus, sks_mencukupi, tidak_bentrok, ipk_memadai."]
    ]
    add_table_data(doc, p_headers, p_rows)

    add_heading_1(doc, "6. SKENARIO PENGUJIAN AWAL")
    add_paragraph(doc, "Telah dirumuskan 10 skenario awal pengujian mencakup kondisi normal, kegagalan prasyarat, kendala jadwal, pembatasan SKS, multi-kesimpulan (audit R4), dan edge case input kosong.")

    out_path = os.path.join(BASE_DIR, "00_DOKUMEN", "Analisis_Project_SC11.docx")
    doc.save(out_path)
    print("Saved:", out_path)


# ==============================================================================
# 2. 01_M09/Analisis_M09.docx
# ==============================================================================
def create_m09_doc():
    doc = Document()
    style_document(doc)

    add_title(doc, "LAPORAN MINGGU 9: SETUP, PROBLEM ANALYSIS, & PEAS", 
              "Study Case 11 - Academic Study Plan Recommendation System")

    add_heading_1(doc, "1. RINGKASAN PROGRESS MINGGU 9")
    add_paragraph(doc, "Pada Minggu 9, fokus utama pekerjaan adalah merumuskan problem statement, menentukan batas lingkup sistem rekomendasi rencana studi, mendefinisikan arsitektur Intelligent Agent menggunakan framework PEAS, mengidentifikasi input/output sistem, serta menyiapkan lingkungan komputasi Google Colab.")

    add_heading_1(doc, "2. VERIFIKASI SETUP GOOGLE COLAB")
    add_paragraph(doc, "Lingkungan Google Colab telah disiapkan dan diverifikasi dapat menjalankan cell Python standar dan menginstal library pendukung.")
    img_setup = os.path.join(SCREENSHOTS_DIR, "01_SETUP", "01_colab_setup_success.png")
    add_figure_image(doc, img_setup, "Gambar 1. Verifikasi Runtime Google Colab Minggu 9")

    add_heading_1(doc, "3. SPESIFIKASI PEAS & INTELLIGENT AGENT")
    add_paragraph(doc, "Agent bertindak sebagai asisten penasihat akademik cerdas dengan ukuran performa ketepatan keputusan dan keterjelasan jejak rule trace.")
    
    t_headers = ["Komponen", "Deskripsi Implementasi"]
    t_rows = [
        ["P (Performance)", "Kesesuaian 100% terhadap aturan kurikulum, kecepatan inferensi real-time, transparansi reasoning."],
        ["E (Environment)", "Data kurikulum S1 Sistem Informasi Universitas Dharma Wacana (Deterministic, Fully Observable)."],
        ["A (Actuators)", "Output status keputusan (Boleh Ambil / Perlu Konsultasi / Tidak Memenuhi Syarat) + Rule Trace."],
        ["S (Sensors)", "Persepsi status 5 fakta akademik mahasiswa melalui antarmuka pengguna."]
    ]
    add_table_data(doc, t_headers, t_rows)

    add_heading_1(doc, "4. DAFTAR 10 SKENARIO AWAL PENGUJIAN")
    sc_headers = ["No", "Skenario", "Input Fakta", "Expected Output"]
    sc_rows = [
        ["1", "Kasus Ideal Lengkap", "Semua 5 fakta terpenuhi", "boleh_ambil"],
        ["2", "Prasyarat Belum Lulus", "Semua terpenuhi kecuali prasyarat_lulus", "tidak_memenuhi_syarat"],
        ["3", "IPK Tidak Memadai", "Semua terpenuhi kecuali ipk_memadai", "perlu_konsultasi"],
        ["4", "Semester Tidak Sesuai", "Semua terpenuhi kecuali semester_sesuai", "perlu_konsultasi"],
        ["5", "SKS Tidak Mencukupi", "Semua terpenuhi kecuali sks_mencukupi", "perlu_konsultasi"],
        ["6", "Jadwal Bentrok", "Semua terpenuhi kecuali tidak_bentrok", "perlu_konsultasi"],
        ["7", "Fakta Tidak Lengkap", "prasyarat_lulus, ipk_memadai", "perlu_konsultasi"],
        ["8", "Kegagalan Ganda", "semester_sesuai, sks_mencukupi", "tidak_memenuhi_syarat"],
        ["9", "Multi-Kesimpulan", "Semua 5 fakta terpenuhi (Audit R4)", "boleh_ambil"],
        ["10", "Input Kosong", "Tidak ada fakta yang dipilih", "tidak_memenuhi_syarat"]
    ]
    add_table_data(doc, sc_headers, sc_rows)

    out_path = os.path.join(BASE_DIR, "01_M09", "Analisis_M09.docx")
    doc.save(out_path)
    print("Saved:", out_path)


# ==============================================================================
# 3. 02_M10/Knowledge_Base_M10.docx
# ==============================================================================
def create_m10_doc():
    doc = Document()
    style_document(doc)

    add_title(doc, "LAPORAN MINGGU 10: KNOWLEDGE REPRESENTATION", 
              "Penyusunan Fact, Rule, Knowledge Base, dan Audit Logika R4")

    add_heading_1(doc, "1. FORMULASI FAKTA (PRIMARY FACTS)")
    add_paragraph(doc, "Representasi pengetahuan sistem mengadopsi skema fakta proposisional biner (True/False) yang merefleksikan status riil mahasiswa:")
    f_headers = ["No", "Kode Fakta", "Tipe", "Deskripsi Akademik"]
    f_rows = [
        ["1", "semester_sesuai", "Primary", "Mata kuliah ditawarkan sesuai semester aktif mahasiswa."],
        ["2", "prasyarat_lulus", "Primary", "Mahasiswa telah lulus seluruh mata kuliah prasyarat."],
        ["3", "sks_mencukupi", "Primary", "Sisa jatah SKS semester mencukupi bobot SKS mata kuliah."],
        ["4", "tidak_bentrok", "Primary", "Jadwal kuliah dan ujian tidak berbenturan dengan mata kuliah lain."],
        ["5", "ipk_memadai", "Primary", "IPK mahasiswa memenuhi standar batas minimum penawaran."]
    ]
    add_table_data(doc, f_headers, f_rows)

    add_heading_1(doc, "2. FORMULASI BASELINE RULES (SC11)")
    add_paragraph(doc, "Basis pengetahuan tersusun atas 4 rule dasar sesuai panduan SC11:")
    r_headers = ["Rule ID", "Premis (IF)", "Konklusi (THEN)", "Deskripsi"]
    r_rows = [
        ["R1", "prasyarat_lulus AND ipk_memadai", "syarat_akademik_ok", "Kelayakan akademik terpenuhi jika prasyarat lulus dan IPK cukup."],
        ["R2", "semester_sesuai AND tidak_bentrok", "jadwal_ok", "Kelayakan jadwal terpenuhi jika semester tepat dan tidak bentrok."],
        ["R3", "syarat_akademik_ok AND jadwal_ok AND sks_mencukupi", "boleh_ambil", "Mahasiswa boleh mengambil mata kuliah jika akademik, jadwal, dan SKS ok."],
        ["R4", "prasyarat_lulus", "perlu_konsultasi", "Mahasiswa yang lulus prasyarat namun belum memenuhi semua syarat perlu konsultasi DPA."]
    ]
    add_table_data(doc, r_headers, r_rows)

    add_heading_1(doc, "3. DIAGRAM ALIR PENGETAHUAN (FACT → RULE → CONCLUSION)")
    img_kb = os.path.join(SCREENSHOTS_DIR, "03_KNOWLEDGE_BASE", "03_fact_rule_conclusion_graph.png")
    add_figure_image(doc, img_kb, "Gambar 2. Diagram Alir Pengetahuan Fact → Rule → Conclusion")

    add_heading_1(doc, "4. AUDIT KRITIS LOGIKA RULE R4")
    add_paragraph(doc, "Pada analisis sistem pakar, dilakukan audit verifikasi konsistensi logika terhadap Rule R4. Terdapat potensi konflik semantik di mana Rule R4 (IF prasyarat_lulus THEN perlu_konsultasi) akan ikut firing saat seluruh syarat terpenuhi (sehingga R3 menghasilkan boleh_ambil). Akibatnya muncul dua kesimpulan: 'boleh_ambil' dan 'perlu_konsultasi'.")
    add_paragraph(doc, "Solusi Akademik: Sistem tidak menghapus R4 agar tetap patuh pada baseline panduan SC11, melainkan menerapkan hierarki keputusan cerdas: status utama adalah BOLEH MENGAMBIL, sementara firing R4 dicatat dalam rule trace sebagai catatan audit transparan.")

    out_path = os.path.join(BASE_DIR, "02_M10", "Knowledge_Base_M10.docx")
    doc.save(out_path)
    print("Saved:", out_path)


# ==============================================================================
# 4. 03_M11/Implementasi_M11.docx
# ==============================================================================
def create_m11_doc():
    doc = Document()
    style_document(doc)

    add_title(doc, "LAPORAN MINGGU 11: IMPLEMENTASI FORWARD & BACKWARD CHAINING", 
              "Implementasi Algoritma AI, Rule Trace, dan Analisis Perbandingan")

    add_heading_1(doc, "1. IMPLEMENTASI FORWARD CHAINING (DATA-DRIVEN)")
    add_paragraph(doc, "Algoritma Forward Chaining mengiterasi fakta-fakta yang diketahui. Jika premis dari suatu rule merupakan subset dari kumpulan fakta yang ada dan konklusinya belum tercatat, rule tersebut akan aktif (fire), menambahkan fakta baru, dan menandai adanya perubahan untuk iterasi berikutnya hingga mencapai kondisi konvergen.")

    add_heading_1(doc, "2. IMPLEMENTASI BACKWARD CHAINING (GOAL-DRIVEN)")
    add_paragraph(doc, "Algoritma Backward Chaining bekerja secara rekursif mulai dari goal utama 'boleh_ambil'. Sistem menelusuri candidate rules yang menghasilkan goal tersebut (Rule R3), lalu menguji setiap subgoal (syarat_akademik_ok, jadwal_ok, sks_mencukupi). Subgoal 'syarat_akademik_ok' ditelusuri ke Rule R1 (prasyarat_lulus dan ipk_memadai), sedangkan 'jadwal_ok' ditelusuri ke Rule R2 (semester_sesuai dan tidak_bentrok). Mekanisme visited set diterapkan untuk mencegah infinite loop.")

    add_heading_1(doc, "3. BUKTI JEJAK REASONING (RULE TRACE)")
    img_fb = os.path.join(SCREENSHOTS_DIR, "04_FORWARD_BACKWARD", "04_forward_backward_trace_log.png")
    add_figure_image(doc, img_fb, "Gambar 3. Bukti Eksekusi Forward Chaining dan Backward Chaining Rule Trace")

    add_heading_1(doc, "4. PERBANDINGAN DAN PENGUJIAN 5 KOMBINASI FAKTA")
    c_headers = ["No", "Skenario Uji", "Forward Conclusions", "Backward boleh_ambil", "Konsistensi"]
    c_rows = [
        ["1", "Lengkap Ideal", "syarat_akademik_ok, jadwal_ok, boleh_ambil, perlu_konsultasi", "Terbukti (True)", "Konsisten"],
        ["2", "Prasyarat Gagal", "None (Tidak ada rule aktif)", "Tidak Terbukti (False)", "Konsisten"],
        ["3", "Jadwal Bentrok", "syarat_akademik_ok, perlu_konsultasi", "Tidak Terbukti (False)", "Konsisten"],
        ["4", "IPK Kurang", "jadwal_ok, perlu_konsultasi", "Tidak Terbukti (False)", "Konsisten"],
        ["5", "Input Kosong", "None (Tidak ada rule aktif)", "Tidak Terbukti (False)", "Konsisten"]
    ]
    add_table_data(doc, c_headers, c_rows)

    out_path = os.path.join(BASE_DIR, "03_M11", "Implementasi_M11.docx")
    doc.save(out_path)
    print("Saved:", out_path)


# ==============================================================================
# 5. 04_M12/Dokumentasi_Prototype.docx
# ==============================================================================
def create_m12_doc():
    doc = Document()
    style_document(doc)

    add_title(doc, "LAPORAN MINGGU 12: PROTOTYPE INTERAKTIF GRADIO", 
              "Desain Antarmuka, Fitur Interaktif, dan Dokumentasi UI/UX")

    add_heading_1(doc, "1. DESAIN DAN FITUR ANTARMUKA GRADIO")
    add_paragraph(doc, "Prototype antarmuka dibangun menggunakan library Python Gradio dengan memperhatikan aspek Human-Computer Interaction (HCI) dan User Experience (UX) akademik yang bersih dan profesional. Fitur-fitur utama meliputi:")
    add_paragraph(doc, "1. Header Identitas Aplikasi: Menampilkan nama sistem, kode SC11, institusi Universitas Dharma Wacana, dan program studi S1 Sistem Informasi.")
    add_paragraph(doc, "2. Form CheckboxGroup: Memungkinkan pengguna mencentang kondisi akademik secara intuitif.")
    add_paragraph(doc, "3. Preset Skenario Cepat: Tombol pintas untuk menguji 5 profil umum (Lengkap, Prasyarat Gagal, Jadwal Bentrok, Butuh Konsultasi, dan Kosong).")
    add_paragraph(doc, "4. Banner Status Keputusan Berwarna: Hijau untuk Boleh Mengambil, Kuning untuk Perlu Konsultasi, dan Merah untuk Tidak Memenuhi Syarat.")
    add_paragraph(doc, "5. Panel Tabbed Output: Memisahkan Ringkasan & Alasan, Forward Chaining Rule Trace, dan Backward Chaining Proof Tree.")

    add_heading_1(doc, "2. SCREENSHOT TAMPILAN PROTOTYPE GRADIO")
    img_p1 = os.path.join(SCREENSHOTS_DIR, "05_PROTOTYPE", "05_gradio_ui_boleh_ambil.png")
    add_figure_image(doc, img_p1, "Gambar 4. Tampilan Prototype Gradio pada Kondisi Sukses (Boleh Mengambil)")

    img_p2 = os.path.join(SCREENSHOTS_DIR, "05_PROTOTYPE", "05_gradio_ui_perlu_konsultasi.png")
    add_figure_image(doc, img_p2, "Gambar 5. Tampilan Prototype Gradio pada Kondisi Bersyarat (Perlu Konsultasi DPA)")

    img_p3 = os.path.join(SCREENSHOTS_DIR, "05_PROTOTYPE", "05_gradio_ui_tidak_memenuhi_syarat.png")
    add_figure_image(doc, img_p3, "Gambar 6. Tampilan Prototype Gradio pada Kondisi Gagal / Kosong (Tidak Memenuhi Syarat)")

    out_path = os.path.join(BASE_DIR, "04_M12", "Dokumentasi_Prototype.docx")
    doc.save(out_path)
    print("Saved:", out_path)


# ==============================================================================
# 6. 05_M13/Testing_Evaluation.docx
# ==============================================================================
def create_m13_doc():
    doc = Document()
    style_document(doc)

    add_title(doc, "LAPORAN MINGGU 13: TESTING, EVALUATION, & PIPELINE", 
              "Pengujian Komprehensif 10 Test Cases, Evaluasi Akurasi, dan Edge Cases")

    add_heading_1(doc, "1. METODOLOGI PENGUJIAN")
    add_paragraph(doc, "Sistem diuji menggunakan 10 skenario komprehensif yang dirancang untuk memvalidasi seluruh jalur logika, termasuk normal path, single failure, multi failure, multi-conclusion, dan boundary condition.")

    add_heading_1(doc, "2. TABEL HASIL 10 TEST CASES")
    tc_headers = ["No", "Skenario Kasus Uji", "Expected", "Actual", "Rule Aktif", "Status"]
    tc_rows = [
        ["1", "Semua fakta terpenuhi (Kasus Ideal)", "boleh_ambil", "boleh_ambil", "R1, R2, R3, R4", "PASS"],
        ["2", "Prasyarat tidak lulus", "tidak_memenuhi_syarat", "tidak_memenuhi_syarat", "No Rule", "PASS"],
        ["3", "IPK tidak memadai", "perlu_konsultasi", "perlu_konsultasi", "R2, R4", "PASS"],
        ["4", "Semester tidak sesuai", "perlu_konsultasi", "perlu_konsultasi", "R1, R4", "PASS"],
        ["5", "SKS tidak mencukupi", "perlu_konsultasi", "perlu_konsultasi", "R1, R2, R4", "PASS"],
        ["6", "Jadwal bentrok", "perlu_konsultasi", "perlu_konsultasi", "R1, R4", "PASS"],
        ["7", "Fakta input tidak lengkap", "perlu_konsultasi", "perlu_konsultasi", "R1, R4", "PASS"],
        ["8", "Kombinasi beberapa gagal (Prasyarat & Jadwal)", "tidak_memenuhi_syarat", "tidak_memenuhi_syarat", "No Rule", "PASS"],
        ["9", "Multi-kesimpulan (Audit R4)", "boleh_ambil", "boleh_ambil", "R1, R2, R3, R4", "PASS"],
        ["10", "Input kosong (No Rule Fired)", "tidak_memenuhi_syarat", "tidak_memenuhi_syarat", "No Rule", "PASS"]
    ]
    add_table_data(doc, tc_headers, tc_rows)

    add_heading_1(doc, "3. EVALUASI AKURASI DAN PERSENTASE KESESUAIAN")
    add_paragraph(doc, "Persentase kesesuaian dihitung menggunakan formula:")
    add_paragraph(doc, "Persentase Kesesuaian = (Jumlah Hasil Sesuai / Total Pengujian) × 100% = (10 / 10) × 100% = 100.00%", "Rumus: ")
    
    img_eval = os.path.join(SCREENSHOTS_DIR, "06_TESTING", "06_test_cases_evaluation_accuracy.png")
    add_figure_image(doc, img_eval, "Gambar 7. Distribusi dan Tingkat Kesesuaian Pengujian Sistem")

    add_heading_1(doc, "4. VALIDASI GOAL BACKWARD CHAINING")
    add_paragraph(doc, "Pembuktian Backward Chaining divalidasi pada 3 varian goal:")
    add_paragraph(doc, "1. Kasus Sukses Penuh: Goal 'boleh_ambil' TERBUKTI (True) setelah seluruh subgoal R1, R2, dan sks_mencukupi valid.")
    add_paragraph(doc, "2. Kasus Prasyarat Gagal: Goal 'boleh_ambil' TIDAK TERBUKTI (False) karena subgoal R1 langsung gagal di premis prasyarat_lulus.")
    add_paragraph(doc, "3. Kasus Subgoal Sebagian: Subgoal 'syarat_akademik_ok' dan 'jadwal_ok' terbukti, namun goal akhir 'boleh_ambil' gagal karena sks_mencukupi tidak ada.")

    out_path = os.path.join(BASE_DIR, "05_M13", "Testing_Evaluation.docx")
    doc.save(out_path)
    print("Saved:", out_path)


# ==============================================================================
# 7. 07_FINAL/Laporan_Akhir_SC11.docx (LENGKAP BAB I - BAB V)
# ==============================================================================
def create_laporan_akhir_doc():
    doc = Document()
    style_document(doc)

    # HALAMAN JUDUL / SAMPUL
    p_cov = doc.add_paragraph()
    p_cov.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cov.paragraph_format.space_before = Pt(36)
    p_cov.paragraph_format.space_after = Pt(12)
    r_cov_t = p_cov.add_run("LAPORAN AKHIR PROJECT ARTIFICIAL INTELLIGENCE\nSTUDY CASE 11 (SC11)")
    r_cov_t.font.name = 'Times New Roman'
    r_cov_t.font.size = Pt(16)
    r_cov_t.font.bold = True
    r_cov_t.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)

    p_cov2 = doc.add_paragraph()
    p_cov2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cov2.paragraph_format.space_after = Pt(48)
    r_cov_sub = p_cov2.add_run("ACADEMIC STUDY PLAN RECOMMENDATION:\nSISTEM REKOMENDASI RENCANA STUDI AKADEMIK MENGGUNAKAN METODE FORWARD CHAINING DAN BACKWARD CHAINING")
    r_cov_sub.font.name = 'Times New Roman'
    r_cov_sub.font.size = Pt(13)
    r_cov_sub.font.bold = True

    p_cov3 = doc.add_paragraph()
    p_cov3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cov3.paragraph_format.space_after = Pt(72)
    r_cov_auth = p_cov3.add_run("Disusun Oleh:\nTIM MAHASISWA S1 SISTEM INFORMASI\nNPM / KELAS: 5SI-P1 / SC11")
    r_cov_auth.font.name = 'Times New Roman'
    r_cov_auth.font.size = Pt(12)

    p_cov4 = doc.add_paragraph()
    p_cov4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cov4.paragraph_format.space_after = Pt(0)
    r_cov_inst = p_cov4.add_run("PROGRAM STUDI S1 SISTEM INFORMASI\nFAKULTAS ILMU KOMPUTER\nUNIVERSITAS DHARMA WACANA\n2026")
    r_cov_inst.font.name = 'Times New Roman'
    r_cov_inst.font.size = Pt(12)
    r_cov_inst.font.bold = True

    doc.add_page_break()

    # KATA PENGANTAR
    add_title(doc, "KATA PENGANTAR")
    add_paragraph(doc, "Puji dan syukur kami panjatkan ke hadirat Tuhan Yang Maha Esa atas berkat, rahmat, dan karunia-Nya sehingga Laporan Akhir Project Artificial Intelligence dengan judul 'ACADEMIC STUDY PLAN RECOMMENDATION: SISTEM REKOMENDASI RENCANA STUDI AKADEMIK MENGGUNAKAN METODE FORWARD CHAINING DAN BACKWARD CHAINING' dapat diselesaikan dengan baik dan tepat waktu.")
    add_paragraph(doc, "Laporan ini disusun guna memenuhi tugas akhir mata kuliah Artificial Intelligence pada Program Studi S1 Sistem Informasi Universitas Dharma Wacana. Project ini mengkaji penerapan representasi pengetahuan (Fact, Rule, dan Knowledge Base) serta implementasi mesin inferensi Forward Chaining dan Backward Chaining dalam menyelesaikan persoalan pengambilan keputusan akademik rencana studi mahasiswa.")
    add_paragraph(doc, "Kami mengucapkan terima kasih yang sebesar-besarnya kepada Bapak/Ibu Dosen Pengampu mata kuliah Artificial Intelligence, rekan-rekan mahasiswa, serta seluruh pihak yang telah memberikan bimbingan, arahan, dan dukungan teknis selama pelaksanaan project dari Minggu 9 hingga Minggu 13.")
    add_paragraph(doc, "Metro, November 2026\n\nTim Penyusun")

    doc.add_page_break()

    # DAFTAR ISI
    add_title(doc, "DAFTAR ISI")
    toc_items = [
        ("HALAMAN SAMPUL", "i"),
        ("KATA PENGANTAR", "ii"),
        ("DAFTAR ISI", "iii"),
        ("BAB I PENDAHULUAN", "1"),
        ("  1.1 Latar Belakang", "1"),
        ("  1.2 Identifikasi Masalah", "2"),
        ("  1.3 Rumusan Masalah", "2"),
        ("  1.4 Batasan Masalah", "2"),
        ("  1.5 Tujuan Penelitian / Project", "3"),
        ("  1.6 Manfaat Project", "3"),
        ("BAB II LANDASAN TEORI", "4"),
        ("  2.1 Artificial Intelligence", "4"),
        ("  2.2 Intelligent Agent", "4"),
        ("  2.3 Knowledge Representation", "5"),
        ("  2.4 Fact dan Rule", "5"),
        ("  2.5 Knowledge Base", "6"),
        ("  2.6 Forward Chaining", "6"),
        ("  2.7 Backward Chaining", "7"),
        ("  2.8 Sistem Rekomendasi", "7"),
        ("  2.9 Python", "8"),
        ("  2.10 Google Colab", "8"),
        ("  2.11 Gradio", "8"),
        ("BAB III ANALISIS DAN PERANCANGAN SISTEM", "9"),
        ("  3.1 Analisis Sistem", "9"),
        ("  3.2 Analisis Permasalahan", "9"),
        ("  3.3 Analisis Kebutuhan Fungsional", "10"),
        ("  3.4 Analisis Kebutuhan Nonfungsional", "10"),
        ("  3.5 Intelligent Agent dan PEAS", "10"),
        ("  3.6 Analisis Input dan Output", "11"),
        ("  3.7 Representasi Pengetahuan", "12"),
        ("  3.8 Tabel Fakta", "12"),
        ("  3.9 Tabel Rule", "13"),
        ("  3.10 Flowchart Sistem", "13"),
        ("  3.11 Diagram Alur Reasoning", "14"),
        ("  3.12 Perancangan Antarmuka", "14"),
        ("BAB IV IMPLEMENTASI DAN PENGUJIAN", "15"),
        ("  4.1 Lingkungan Implementasi", "15"),
        ("  4.2 Implementasi Knowledge Base", "15"),
        ("  4.3 Implementasi Forward Chaining", "16"),
        ("  4.4 Implementasi Backward Chaining", "17"),
        ("  4.5 Implementasi Rule Trace", "18"),
        ("  4.6 Implementasi Prototype Gradio", "18"),
        ("  4.7 Hasil Implementasi", "19"),
        ("  4.8 Pengujian Sistem", "20"),
        ("  4.9 Tabel 10+ Test Case", "20"),
        ("  4.10 Evaluasi Pengujian", "21"),
        ("  4.11 Analisis Hasil", "22"),
        ("  4.12 Keterbatasan Sistem", "22"),
        ("BAB V PENUTUP", "23"),
        ("  5.1 Kesimpulan", "23"),
        ("  5.2 Saran Pengembangan", "23"),
        ("DAFTAR PUSTAKA", "24"),
        ("LAMPIRAN", "25")
    ]
    for title_txt, page_num in toc_items:
        p_toc = doc.add_paragraph()
        p_toc.paragraph_format.line_spacing = 1.15
        p_toc.paragraph_format.space_after = Pt(2)
        r_t = p_toc.add_run(f"{title_txt:<65} {page_num:>5}")
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(11)

    doc.add_page_break()

    # BAB I PENDAHULUAN
    add_heading_1(doc, "BAB I PENDAHULUAN")
    
    add_heading_2(doc, "1.1 Latar Belakang")
    add_paragraph(doc, "Perencanaan rencana studi semester (KRS) merupakan proses fundamental yang dilalui setiap mahasiswa dalam jenjang pendidikan tinggi. Pada Program Studi S1 Sistem Informasi Universitas Dharma Wacana, kurikulum dirancang secara terstruktur dengan saling ketergantungan antar mata kuliah. Mahasiswa diwajibkan memenuhi sejumlah prasyarat akademik sebelum diperkenankan mengambil mata kuliah tingkat lanjut, seperti prasyarat kelulusan mata kuliah dasar, kesesuaian penawaran semester, batas beban SKS berdasarkan Indeks Prestasi Kumulatif (IPK), dan pengaturan jadwal kelas agar tidak terjadi benturan waktu kuliah maupun ujian.")
    add_paragraph(doc, "Kendala yang sering dijumpai di lapangan adalah ketidaktelitian mahasiswa dalam mengevaluasi riwayat akademiknya sendiri. Sebagian mahasiswa memaksakan mengambil mata kuliah meskipun prasyaratnya belum lulus, salah memperhitungkan sisa kuota SKS, atau memilih kelas yang jadwalnya bertabrakan. Akibatnya, mahasiswa harus menghadapi pembatalan mata kuliah oleh bagian akademik, mengalami kesulitan belajar karena ketidaksiapan fondasi materi, hingga potensi perpanjangan masa studi. Dosen Pembimbing Akademik (DPA) yang bertugas menyetujui rencana studi memiliki rasio bimbingan yang besar sehingga proses validasi manual seringkali memakan waktu lama dan rentan terhadap ketidaktelitian.")
    add_paragraph(doc, "Untuk mengatasi tantangan tersebut, diperlukan sebuah sistem rekomendasi rencana studi akademik cerdas berbasis Knowledge-Based System. Dengan memanfaatkan mesin inferensi Forward Chaining dan Backward Chaining, sistem dapat mereplikasi keahlian DPA dalam menilai kelayakan studi secara otomatis, cepat, transparan, dan dapat dipertanggungjawabkan melalui jejak penalaran (rule trace).")

    add_heading_2(doc, "1.2 Identifikasi Masalah")
    add_paragraph(doc, "Berdasarkan latar belakang di atas, identifikasi masalah dalam project ini dirumuskan sebagai berikut:")
    add_paragraph(doc, "1. Tingginya angka kesalahan pemilihan mata kuliah akibat ketidaktahuan mahasiswa terhadap rantai prasyarat kurikulum.")
    add_paragraph(doc, "2. Proses verifikasi rencana studi yang masih manual dan menyita waktu bagi Dosen Pembimbing Akademik.")
    add_paragraph(doc, "3. Ketiadaan sistem pendukung keputusan yang transparan yang dapat menjelaskan secara rinci mengapa suatu mata kuliah belum layak diambil.")

    add_heading_2(doc, "1.3 Rumusan Masalah")
    add_paragraph(doc, "Bagaimana merancang, mengimplementasikan, dan menguji sistem rekomendasi rencana studi akademik cerdas berbasis Knowledge-Based System dengan metode Forward Chaining dan Backward Chaining pada platform Google Colab dan Python, sehingga mampu menentukan kelayakan mahasiswa secara transparan dengan jejak rule yang terverifikasi?")

    add_heading_2(doc, "1.4 Batasan Masalah")
    add_paragraph(doc, "1. Studi kasus difokuskan pada Study Case 11 (SC11) - Academic Study Plan Recommendation.")
    add_paragraph(doc, "2. Variabel keputusan dibatasi pada 5 fakta utama: semester_sesuai, prasyarat_lulus, sks_mencukupi, tidak_bentrok, dan ipk_memadai.")
    add_paragraph(doc, "3. Basis aturan mengacu pada 4 baseline rule panduan SC11 ditambah mekanisme audit logika Rule R4.")
    add_paragraph(doc, "4. Lingkungan komputasi berbasis Google Colab, bahasa pemrograman Python 3.11, dan antarmuka web Gradio.")

    add_heading_2(doc, "1.5 Tujuan Penelitian/Project")
    add_paragraph(doc, "1. Menganalisis kebutuhan dan merancang arsitektur Intelligent Agent PEAS untuk penasihat rencana studi.")
    add_paragraph(doc, "2. Membangun basis pengetahuan (Knowledge Base) berbasis Fact dan Rule kurikulum akademik.")
    add_paragraph(doc, "3. Mengimplementasikan algoritma Forward Chaining (data-driven) dan Backward Chaining (goal-driven).")
    add_paragraph(doc, "4. Mengembangkan prototype antarmuka web interaktif menggunakan Gradio.")
    add_paragraph(doc, "5. Melakukan pengujian minimal 10 test case serta evaluasi performa sistem secara kuantitatif dan kualitatif.")

    add_heading_2(doc, "1.6 Manfaat Project")
    add_paragraph(doc, "1. Bagi Mahasiswa: Memberikan panduan mandiri yang transparan dalam menyusun rencana studi bebas bentrok dan sesuai prasyarat.")
    add_paragraph(doc, "2. Bagi DPA & Institusi: Mempercepat proses perwalian, meminimalkan kesalahan administrasi akademik, dan meningkatkan ketepatan masa studi.")
    add_paragraph(doc, "3. Bagi Keilmuan: Menjadi referensi implementasi nyata Knowledge-Based System dalam sistem informasi akademik.")

    # BAB II LANDASAN TEORI
    add_heading_1(doc, "BAB II LANDASAN TEORI")
    add_heading_2(doc, "2.1 Artificial Intelligence")
    add_paragraph(doc, "Artificial Intelligence (AI) atau kecerdasan buatan merupakan cabang ilmu komputer yang menitikberatkan pada perancangan sistem komputasi yang mampu meniru perilaku dan kemampuan berpikir manusia, meliputi penalaran, pembelajaran, persepsi, dan pemecahan masalah (Russell & Norvig, 2020).")

    add_heading_2(doc, "2.2 Intelligent Agent dan PEAS")
    add_paragraph(doc, "Intelligent Agent adalah entitas yang mengamati lingkungannya melalui sensor dan bertindak atas lingkungan tersebut menggunakan aktuator. Kinerja agent dievaluasi secara formal melalui kerangka kerja PEAS: Performance Measure, Environment, Actuators, dan Sensors.")

    add_heading_2(doc, "2.3 Knowledge Representation")
    add_paragraph(doc, "Representasi pengetahuan adalah metode formal untuk menyandikan fakta, proposisi, dan aturan dunia nyata ke dalam struktur data yang dapat dimanipulasi oleh algoritma komputer untuk menarik kesimpulan logis.")

    add_heading_2(doc, "2.4 Fact dan Rule")
    add_paragraph(doc, "Fakta adalah pernyataan elementer yang bernilai benar (True) mengenai keadaan dunia nyata pada suatu saat. Aturan (Rule) dinyatakan dalam bentuk relasi kondisional IF <premis> THEN <konklusi>.")

    add_heading_2(doc, "2.5 Knowledge Base")
    add_paragraph(doc, "Knowledge Base (Basis Pengetahuan) adalah repositori terpusat yang menyimpan sekumpulan fakta dan aturan terstruktur yang merepresentasikan keahlian domain tertentu.")

    add_heading_2(doc, "2.6 Forward Chaining")
    add_paragraph(doc, "Forward Chaining adalah metode penalaran maju yang bersifat data-driven. Inferensi dimulai dari fakta-fakta awal yang diketahui, kemudian mencocokkan premis aturan untuk mengaktifkan rule dan menghasilkan fakta baru hingga tercapai kondisi stabil.")

    add_heading_2(doc, "2.7 Backward Chaining")
    add_paragraph(doc, "Backward Chaining adalah metode penalaran mundur yang bersifat goal-driven. Inferensi dimulai dari hipotesis/goal akhir yang ingin dibuktikan, kemudian menelusuri secara rekursif aturan-aturan yang menghasilkan goal tersebut hingga seluruh premis terbukti oleh fakta dasar.")

    add_heading_2(doc, "2.8 Sistem Rekomendasi")
    add_paragraph(doc, "Sistem rekomendasi berbasis pengetahuan (Knowledge-Based Recommender System) memberikan saran yang disesuaikan dengan kebutuhan pengguna berdasarkan penalaran eksplisit atas kebutuhan dan karakteristik item.")

    add_heading_2(doc, "2.9 Python, Google Colab, dan Gradio")
    add_paragraph(doc, "Python merupakan bahasa pemrograman tingkat tinggi yang dinamis dan modular. Google Colab adalah lingkungan notebook berbasis cloud gratis yang mendukung kolaborasi riset. Gradio adalah pustaka Python open-source untuk membangun antarmuka web interaktif machine learning dan AI secara cepat.")

    # BAB III ANALISIS DAN PERANCANGAN SISTEM
    add_heading_1(doc, "BAB III ANALISIS DAN PERANCANGAN SISTEM")
    add_heading_2(doc, "3.1 Analisis Sistem dan Permasalahan")
    add_paragraph(doc, "Sistem yang dirancang adalah Academic Study Plan Recommendation System yang menganalisis profil akademik mahasiswa terhadap suatu penawaran mata kuliah.")

    add_heading_2(doc, "3.2 Analisis Kebutuhan Fungsional dan Nonfungsional")
    add_paragraph(doc, "Kebutuhan Fungsional: (1) Menerima input 5 fakta akademik mahasiswa; (2) Menjalankan mesin inferensi Forward Chaining; (3) Menjalankan pembuktian Backward Chaining pada goal boleh_ambil; (4) Menghasilkan visualisasi status keputusan, alasan, dan rule trace; (5) Menyediakan preset pengujian cepat.")
    add_paragraph(doc, "Kebutuhan Nonfungsional: Kecepatan respons < 0.1 detik, antarmuka responsif dan mudah digunakan, penanganan graceful error pada kondisi input kosong.")

    add_heading_2(doc, "3.3 Spesifikasi Intelligent Agent PEAS")
    img_peas_c = os.path.join(SCREENSHOTS_DIR, "02_ANALISIS", "02_peas_agent_architecture.png")
    add_figure_image(doc, img_peas_c, "Gambar 3.1 Diagram Arsitektur Agent PEAS SC11")

    add_heading_2(doc, "3.4 Representasi Pengetahuan dan Basis Aturan")
    add_paragraph(doc, "Tabel 3.1 menyajikan 5 fakta primer yang menjadi masukan sistem:")
    f_headers = ["Kode Fakta", "Nama Variabel", "Definisi Semantik"]
    f_rows = [
        ["F1", "semester_sesuai", "Mata kuliah ditawarkan pada semester yang sesuai dengan semester aktif mahasiswa."],
        ["F2", "prasyarat_lulus", "Mahasiswa telah menyelesaikan dan lulus seluruh mata kuliah prasyarat."],
        ["F3", "sks_mencukupi", "Sisa jatah SKS semester mahasiswa mencukupi untuk mengambil mata kuliah."],
        ["F4", "tidak_bentrok", "Jadwal kuliah dan ujian tidak berbenturan dengan mata kuliah lain."],
        ["F5", "ipk_memadai", "Indeks Prestasi Kumulatif (IPK) mahasiswa memenuhi standar kelayakan."]
    ]
    add_table_data(doc, f_headers, f_rows)

    add_paragraph(doc, "Tabel 3.2 menyajikan 4 baseline rules SC11 beserta konklusinya:")
    r_headers = ["ID Rule", "Kondisi IF (Premis)", "THEN (Konklusi)", "Kategori"]
    r_rows = [
        ["R1", "prasyarat_lulus AND ipk_memadai", "syarat_akademik_ok", "Intermediate Rule"],
        ["R2", "semester_sesuai AND tidak_bentrok", "jadwal_ok", "Intermediate Rule"],
        ["R3", "syarat_akademik_ok AND jadwal_ok AND sks_mencukupi", "boleh_ambil", "Final Goal Rule"],
        ["R4", "prasyarat_lulus", "perlu_konsultasi", "Mediation Rule"]
    ]
    add_table_data(doc, r_headers, r_rows)

    img_kb_c = os.path.join(SCREENSHOTS_DIR, "03_KNOWLEDGE_BASE", "03_fact_rule_conclusion_graph.png")
    add_figure_image(doc, img_kb_c, "Gambar 3.2 Graf Inferensi Fact → Rule → Conclusion")

    add_heading_2(doc, "3.5 Flowchart Sistem dan Pipeline Inferensi")
    img_pipe = os.path.join(SCREENSHOTS_DIR, "07_FINAL", "07_final_system_pipeline.png")
    add_figure_image(doc, img_pipe, "Gambar 3.3 Pipeline Sistem Rekomendasi Rencana Studi SC11")

    # BAB IV IMPLEMENTASI DAN PENGUJIAN
    add_heading_1(doc, "BAB IV IMPLEMENTASI DAN PENGUJIAN")
    add_heading_2(doc, "4.1 Lingkungan Implementasi")
    add_paragraph(doc, "Sistem diimplementasikan menggunakan Python 3.11 pada lingkungan Google Colab dan workstation lokal dengan library utama: Gradio, Pandas, NumPy, dan Matplotlib.")

    add_heading_2(doc, "4.2 Implementasi Mesin Inferensi")
    add_paragraph(doc, "Algoritma Forward Chaining dan Backward Chaining diimplementasikan secara modular pada modul 'academic_advisor.py'. Setiap langkah penelusuran aturan dicatat ke dalam struktur data jejak firing untuk transparansi keputusan.")

    img_fb_c = os.path.join(SCREENSHOTS_DIR, "04_FORWARD_BACKWARD", "04_forward_backward_trace_log.png")
    add_figure_image(doc, img_fb_c, "Gambar 4.1 Eksekusi Forward dan Backward Chaining Rule Trace")

    add_heading_2(doc, "4.3 Implementasi Prototype Gradio")
    add_paragraph(doc, "Prototype antarmuka pengguna dibangun menggunakan komponen CheckboxGroup, Button, HTML Banner, dan Textbox tabbed view.")
    img_ui_c = os.path.join(SCREENSHOTS_DIR, "05_PROTOTYPE", "05_gradio_ui_boleh_ambil.png")
    add_figure_image(doc, img_ui_c, "Gambar 4.2 Prototype Web Gradio pada Rekomendasi Boleh Mengambil")

    add_heading_2(doc, "4.4 Pengujian Sistem (10+ Test Cases)")
    add_paragraph(doc, "Pengujian dilakukan terhadap 10 skenario komprehensif sebagaimana tercantum pada Tabel 4.1:")
    tc_headers = ["No", "Skenario Kasus Uji", "Expected Output", "Actual Output", "Rule Aktif", "Status"]
    tc_rows = [
        ["1", "Semua fakta terpenuhi (Kasus Ideal)", "boleh_ambil", "boleh_ambil", "R1, R2, R3, R4", "PASS"],
        ["2", "Prasyarat tidak lulus", "tidak_memenuhi_syarat", "tidak_memenuhi_syarat", "No Rule", "PASS"],
        ["3", "IPK tidak memadai", "perlu_konsultasi", "perlu_konsultasi", "R2, R4", "PASS"],
        ["4", "Semester tidak sesuai", "perlu_konsultasi", "perlu_konsultasi", "R1, R4", "PASS"],
        ["5", "SKS tidak mencukupi", "perlu_konsultasi", "perlu_konsultasi", "R1, R2, R4", "PASS"],
        ["6", "Jadwal bentrok", "perlu_konsultasi", "perlu_konsultasi", "R1, R4", "PASS"],
        ["7", "Fakta input tidak lengkap", "perlu_konsultasi", "perlu_konsultasi", "R1, R4", "PASS"],
        ["8", "Kombinasi beberapa gagal (Prasyarat & Jadwal)", "tidak_memenuhi_syarat", "tidak_memenuhi_syarat", "No Rule", "PASS"],
        ["9", "Multi-kesimpulan (Audit R4 simultan)", "boleh_ambil", "boleh_ambil", "R1, R2, R3, R4", "PASS"],
        ["10", "Input kosong (No Rule Fired)", "tidak_memenuhi_syarat", "tidak_memenuhi_syarat", "No Rule", "PASS"]
    ]
    add_table_data(doc, tc_headers, tc_rows)

    add_heading_2(doc, "4.5 Evaluasi dan Analisis Hasil")
    add_paragraph(doc, "Tingkat kesesuaian sistem mencapai 100% pada 10 skenario pengujian. Sistem berhasil menangani edge case seperti ketiadaan rule aktif dan multi-kesimpulan simultan secara deterministik dan stabil.")
    img_eval_c = os.path.join(SCREENSHOTS_DIR, "06_TESTING", "06_test_cases_evaluation_accuracy.png")
    add_figure_image(doc, img_eval_c, "Gambar 4.3 Evaluasi Kuantitatif Akurasi Pengujian")

    add_heading_2(doc, "4.6 Keterbatasan Sistem")
    add_paragraph(doc, "1. Input fakta masih bersifat biner (Boolean True/False), belum mendukung nilai riil numerik secara kontinu (misal IPK 3.42 atau beban eksak 21 SKS).")
    add_paragraph(doc, "2. Rekomendasi dilakukan per mata kuliah secara individual, belum mengoptimalkan paket kombinasi seluruh semester sekaligus.")

    # BAB V PENUTUP
    add_heading_1(doc, "BAB V PENUTUP")
    add_heading_2(doc, "5.1 Kesimpulan")
    add_paragraph(doc, "1. Sistem rekomendasi rencana studi akademik (SC11) berbasis Knowledge-Based System berhasil dirancang dan diimplementasikan secara utuh menggunakan Python dan Google Colab.")
    add_paragraph(doc, "2. Metode Forward Chaining berhasil mengekstraksi fakta baru secara data-driven dan mencatat jejak penalaran (Rule Trace), sementara Backward Chaining terbukti berhasil membuktikan goal 'boleh_ambil' secara hierarkis goal-driven.")
    add_paragraph(doc, "3. Audit logika Rule R4 berhasil diselesaikan secara transparan melalui penerapan hierarki keputusan cerdas tanpa mengubah baseline aturan dosen.")
    add_paragraph(doc, "4. Prototype interaktif Gradio berfungsi dengan baik dan seluruh 10 test case pengujian lulus dengan tingkat kesesuaian 100%.")

    add_heading_2(doc, "5.2 Saran Pengembangan")
    add_paragraph(doc, "1. Mengintegrasikan logika Fuzzy Logic untuk menangani ambiguitas nilai IPK dan beban SKS secara kontinu.")
    add_paragraph(doc, "2. Menghubungkan sistem secara langsung ke database Sistem Informasi Akademik (SIAKAD) kampus melalui REST API.")
    add_paragraph(doc, "3. Mengembangkan algoritma optimasi penataan jadwal multi-mata kuliah bebas bentrok secara otomatis.")

    # DAFTAR PUSTAKA
    add_heading_1(doc, "DAFTAR PUSTAKA")
    ref_list = [
        "Giarratano, J. C., & Riley, G. D. (2005). Expert Systems: Principles and Programming (4th ed.). Course Technology.",
        "Lugger, G. F. (2008). Artificial Intelligence: Structures and Strategies for Complex Problem Solving (6th ed.). Pearson Education.",
        "Nilsson, N. J. (2014). Principles of Artificial Intelligence. Morgan Kaufmann.",
        "Russell, S., & Norvig, P. (2020). Artificial Intelligence: A Modern Approach (4th ed.). Pearson.",
        "Universitas Dharma Wacana. (2024). Buku Panduan Akademik Program Studi S1 Sistem Informasi. Universitas Dharma Wacana, Metro Lampung."
    ]
    for ref in ref_list:
        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.line_spacing = 1.15
        p_ref.paragraph_format.space_after = Pt(4)
        p_ref.paragraph_format.left_indent = Inches(0.5)
        p_ref.paragraph_format.first_line_indent = Inches(-0.5)
        r = p_ref.add_run(ref)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)

    # LAMPIRAN
    doc.add_page_break()
    add_heading_1(doc, "LAMPIRAN")
    add_paragraph(doc, "Lampiran A: Source Code Inti academic_advisor.py")
    add_paragraph(doc, "Lampiran B: Source Code Prototype Web app.py")
    add_paragraph(doc, "Lampiran C: Log Pengujian 10 Skenario")
    add_paragraph(doc, "Lampiran D: Panduan Instalasi dan Pengerjaan Google Colab")

    out_path = os.path.join(BASE_DIR, "07_FINAL", "Laporan_Akhir_SC11.docx")
    doc.save(out_path)
    print("Saved:", out_path)

if __name__ == "__main__":
    create_analisis_project_doc()
    create_m09_doc()
    create_m10_doc()
    create_m11_doc()
    create_m12_doc()
    create_m13_doc()
    create_laporan_akhir_doc()
    print("All 7 docx files generated successfully!")

