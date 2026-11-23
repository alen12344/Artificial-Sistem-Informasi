"""
Script to generate the official academic PowerPoint presentation (Presentasi_SC11.pptx).
Includes 12 structured slides with speaker notes, tables, and embedded diagrams.
"""

import os
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

BASE_DIR = os.path.abspath("AI_SC11_Rencana_Studi")
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "08_SCREENSHOTS")
OUTPUT_PPTX = os.path.join(BASE_DIR, "07_FINAL", "Presentasi_SC11.pptx")

# Palette Colors
PRIMARY = RGBColor(0x1E, 0x3A, 0x8A)      # Deep Blue
SECONDARY = RGBColor(0x25, 0x63, 0xEB)    # Royal Blue
ACCENT = RGBColor(0x10, 0xB9, 0x81)       # Emerald Green
TEXT_DARK = RGBColor(0x1F, 0x29, 0x37)    # Charcoal Dark
TEXT_MUTED = RGBColor(0x64, 0x74, 0x8B)   # Slate Gray
BG_LIGHT = RGBColor(0xF8, 0xFA, 0xFC)     # Soft Background
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

def add_header(slide, title_text, category_text="SC11 - ARTIFICIAL INTELLIGENCE"):
    # Header background strip
    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(1.1))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = PRIMARY
    top_bar.line.color.rgb = PRIMARY

    # Title text
    txBox = slide.shapes.add_textbox(Inches(0.6), Inches(0.12), Inches(8.8), Inches(0.85))
    tf = txBox.text_frame
    tf.word_wrap = True
    
    p_cat = tf.paragraphs[0]
    p_cat.text = category_text.upper()
    p_cat.font.size = Pt(9.5)
    p_cat.font.bold = True
    p_cat.font.color.rgb = RGBColor(0x93, 0xC5, 0xFD)

    p_title = tf.add_paragraph()
    p_title.text = title_text
    p_title.font.size = Pt(17)
    p_title.font.bold = True
    p_title.font.color.rgb = WHITE

def set_speaker_notes(slide, notes_text):
    notes_slide = slide.notes_slide
    text_frame = notes_slide.notes_text_frame
    text_frame.text = notes_text

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(5.625) # 16:9 widescreen ratio
    blank_layout = prs.slide_layouts[6]

    # =========================================================
    # SLIDE 1: COVER
    # =========================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(10), Inches(5.625))
    bg.fill.solid()
    bg.fill.fore_color.rgb = PRIMARY
    bg.line.fill.background()

    tb = s1.shapes.add_textbox(Inches(0.8), Inches(1.2), Inches(8.4), Inches(3.2))
    tf = tb.text_frame
    tf.word_wrap = True

    p0 = tf.paragraphs[0]
    p0.text = "PROJECT ARTIFICIAL INTELLIGENCE — STUDY CASE 11"
    p0.font.size = Pt(12)
    p0.font.bold = True
    p0.font.color.rgb = RGBColor(0x93, 0xC5, 0xFD)

    p1 = tf.add_paragraph()
    p1.text = "Academic Study Plan Recommendation"
    p1.font.size = Pt(28)
    p1.font.bold = True
    p1.font.color.rgb = WHITE

    p2 = tf.add_paragraph()
    p2.text = "Sistem Rekomendasi Rencana Studi Mahasiswa Berbasis Knowledge-Based System\nMenggunakan Forward Chaining dan Backward Chaining"
    p2.font.size = Pt(13)
    p2.font.color.rgb = RGBColor(0xBF, 0xDB, 0xFE)

    p3 = tf.add_paragraph()
    p3.space_before = Pt(24)
    p3.text = "Program Studi S1 Sistem Informasi | Universitas Dharma Wacana | 2026"
    p3.font.size = Pt(11)
    p3.font.color.rgb = WHITE

    set_speaker_notes(s1, "Selamat pagi/siang Bapak/Ibu Dosen penguji dan rekan-rekan. Pada kesempatan kali ini, kami mempresentasikan hasil pengerjaan Project AI Study Case 11 mengenai Academic Study Plan Recommendation System, yang mengimplementasikan metode penalaran maju dan mundur secara transparan.")

    # =========================================================
    # SLIDE 2: LATAR BELAKANG
    # =========================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Latar Belakang Permasalahan Akademik")
    
    tb2 = s2.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(8.4), Inches(3.8))
    tf2 = tb2.text_frame
    tf2.word_wrap = True
    
    bullets2 = [
        ("Kompleksitas Kurikulum Perguruan Tinggi", "Pengambilan mata kuliah pada S1 Sistem Informasi memiliki prasyarat ketat, batasan semester, kuota SKS, dan pencegahan jadwal bentrok."),
        ("Tingginya Kesalahan Pemilihan Studi Manual", "Banyak mahasiswa salah memperhitungkan kelulusan prasyarat atau jadwal sehingga terkena pembatalan mata kuliah oleh bagian akademik."),
        ("Keterbatasan Waktu Konsultasi DPA", "Dosen Pembimbing Akademik membimbing puluhan mahasiswa dalam waktu perwalian yang singkat, rentan terhadap human error."),
        ("Kebutuhan Sistem Cerdas Transparan", "Dibutuhkan sistem yang tidak hanya memberi keputusan boleh/tidaknya, melainkan menyediakan alasan dan jejak penelusuran aturan (Rule Trace).")
    ]
    for i, (title, desc) in enumerate(bullets2):
        p = tf2.paragraphs[0] if i == 0 else tf2.add_paragraph()
        p.space_after = Pt(12)
        r_t = p.add_run()
        r_t.text = f"• {title}: "
        r_t.font.bold = True
        r_t.font.size = Pt(13)
        r_t.font.color.rgb = PRIMARY
        r_d = p.add_run()
        r_d.text = desc
        r_d.font.size = Pt(12)
        r_d.font.color.rgb = TEXT_DARK

    set_speaker_notes(s2, "Slide ini menjelaskan latar belakang mengapa sistem ini krusial: mahasiswa sering salah ambil mata kuliah prasyarat, jadwal bentrok, dan kuota SKS berlebih. Konsultasi manual DPA butuh bantuan sistem pendukung keputusan yang transparan.")

    # =========================================================
    # SLIDE 3: RUMUSAN MASALAH & PROBLEM STATEMENT
    # =========================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Rumusan Masalah & Problem Statement")

    box_l = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(4.0), Inches(3.6))
    box_l.fill.solid()
    box_l.fill.fore_color.rgb = RGBColor(0xEE, 0xF2, 0xFF)
    box_l.line.color.rgb = SECONDARY
    tf_l = box_l.text_frame
    tf_l.word_wrap = True
    p_l1 = tf_l.paragraphs[0]
    p_l1.text = "RUMUSAN MASALAH"
    p_l1.font.bold = True
    p_l1.font.size = Pt(13)
    p_l1.font.color.rgb = PRIMARY
    p_l2 = tf_l.add_paragraph()
    p_l2.space_before = Pt(8)
    p_l2.text = "Bagaimana merancang Knowledge-Based System menggunakan Forward Chaining dan Backward Chaining yang mampu mengevaluasi kelayakan rencana studi mahasiswa secara akurat, deterministik, dan dapat menjelaskan jejak penalarannya (rule trace)?"
    p_l2.font.size = Pt(11)
    p_l2.font.color.rgb = TEXT_DARK

    box_r = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.2), Inches(1.5), Inches(4.0), Inches(3.6))
    box_r.fill.solid()
    box_r.fill.fore_color.rgb = RGBColor(0xEC, 0xFD, 0xF5)
    box_r.line.color.rgb = ACCENT
    tf_r = box_r.text_frame
    tf_r.word_wrap = True
    p_r1 = tf_r.paragraphs[0]
    p_r1.text = "PROBLEM STATEMENT"
    p_r1.font.bold = True
    p_r1.font.size = Pt(13)
    p_r1.font.color.rgb = RGBColor(0x04, 0x78, 0x57)
    p_r2 = tf_r.add_paragraph()
    p_r2.space_before = Pt(8)
    p_r2.text = "Kondisi: Pengisian KRS manual rawan pelanggaran prasyarat dan bentrok jadwal.\n\nMasalah: Pembatalan mata kuliah dan kelulusan mahasiswa tertunda.\n\nSolusi: Sistem cerdas berbasis aturan yang memverifikasi 5 fakta akademik dan memberikan rekomendasi disertai bukti pembuktian."
    p_r2.font.size = Pt(11)
    p_r2.font.color.rgb = TEXT_DARK

    set_speaker_notes(s3, "Rumusan masalah menitikberatkan pada perancangan inferensi cerdas ganda: maju dan mundur. Problem statement menyoroti gap antara proses manual mahasiswa dan kebutuhan solusi otomatis terverifikasi.")

    # =========================================================
    # SLIDE 4: TUJUAN PROJECT
    # =========================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Tujuan & Sasaran Project (SC11)")

    goals = [
        ("1. Knowledge Representation", "Memetakan aturan akademik kurikulum ke dalam 5 Fakta Primer dan 4 Baseline Rules."),
        ("2. Dual Inference Engine", "Mengembangkan algoritma Forward Chaining (data-driven) dan Backward Chaining (goal-driven)."),
        ("3. Audit Konsistensi Logika", "Mengaudit potensi konflik semantik Rule R4 dan memberikan resolusi hierarki yang transparan."),
        ("4. Interactive Gradio Prototype", "Membangun prototype antarmuka web interaktif yang modern, responsif, dan mudah digunakan."),
        ("5. Comprehensive Testing (≥10 Cases)", "Menguji kehandalan sistem pada 10 skenario uji (success, failure, boundary, edge case).")
    ]
    tb4 = s4.shapes.add_textbox(Inches(0.8), Inches(1.4), Inches(8.4), Inches(3.8))
    tf4 = tb4.text_frame
    tf4.word_wrap = True
    for i, (g_title, g_desc) in enumerate(goals):
        p = tf4.paragraphs[0] if i == 0 else tf4.add_paragraph()
        p.space_after = Pt(8)
        r_t = p.add_run()
        r_t.text = f"{g_title}: "
        r_t.font.bold = True
        r_t.font.size = Pt(12.5)
        r_t.font.color.rgb = PRIMARY
        r_d = p.add_run()
        r_d.text = g_desc
        r_d.font.size = Pt(11.5)
        r_d.font.color.rgb = TEXT_DARK

    set_speaker_notes(s4, "Ada lima sasaran utama yang diselesaikan dalam project ini: representasi pengetahuan, implementasi mesin inferensi ganda, audit rule R4, pembuatan antarmuka web Gradio, dan pengujian minimal 10 test case.")

    # =========================================================
    # SLIDE 5: INTELLIGENT AGENT & PEAS
    # =========================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Intelligent Agent & Spesifikasi PEAS")

    img_peas_p = os.path.join(SCREENSHOTS_DIR, "02_ANALISIS", "02_peas_agent_architecture.png")
    if os.path.exists(img_peas_p):
        s5.shapes.add_picture(img_peas_p, Inches(0.8), Inches(1.4), Inches(8.4), Inches(3.8))

    set_speaker_notes(s5, "Kerangka PEAS menjabarkan: Performance Measure (akurasi 100%, transparansi trace), Environment (Kurikulum S1 SI, jadwal, kuota SKS), Actuators (status rekomendasi, rule trace), dan Sensors (5 checkbox fakta akademik).")

    # =========================================================
    # SLIDE 6: KNOWLEDGE REPRESENTATION (5 FAKTA UTAMA)
    # =========================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "Representasi Pengetahuan: 5 Fakta Utama")

    tb6 = s6.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(8.4), Inches(4.0))
    tf6 = tb6.text_frame
    tf6.word_wrap = True

    facts_list = [
        ("1. semester_sesuai", "Mata kuliah ditawarkan pada semester yang sesuai dengan semester aktif mahasiswa (kurikulum ganjil/genap)."),
        ("2. prasyarat_lulus", "Mahasiswa telah menyelesaikan dan lulus seluruh mata kuliah prasyarat dengan nilai minimum kelulusan."),
        ("3. sks_mencukupi", "Sisa jatah SKS semester mahasiswa mencukupi untuk mengambil bobot mata kuliah yang diajukan."),
        ("4. tidak_bentrok", "Jadwal kuliah dan jadwal ujian tidak berbenturan dengan mata kuliah lain yang sudah disetujui."),
        ("5. ipk_memadai", "Indeks Prestasi Kumulatif (IPK) mahasiswa memenuhi standar kelayakan minimum penawaran.")
    ]
    for i, (fn, fd) in enumerate(facts_list):
        p = tf6.paragraphs[0] if i == 0 else tf6.add_paragraph()
        p.space_after = Pt(10)
        r_f = p.add_run()
        r_f.text = f"• {fn}\n"
        r_f.font.bold = True
        r_f.font.size = Pt(12)
        r_f.font.color.rgb = SECONDARY
        r_d = p.add_run()
        r_d.text = f"  {fd}"
        r_d.font.size = Pt(11)
        r_d.font.color.rgb = TEXT_DARK

    set_speaker_notes(s6, "Representasi pengetahuan dimulai dari 5 fakta utama ini. Setiap fakta mewakili proposisi biner yang diverifikasi dari sistem informasi akademik sebelum mahasiswa diperbolehkan mengambil mata kuliah.")

    # =========================================================
    # SLIDE 7: KNOWLEDGE BASE, BASELINE RULES & AUDIT R4
    # =========================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Baseline Rules & Audit Logika Rule R4")

    img_kb_p = os.path.join(SCREENSHOTS_DIR, "03_KNOWLEDGE_BASE", "03_fact_rule_conclusion_graph.png")
    if os.path.exists(img_kb_p):
        s7.shapes.add_picture(img_kb_p, Inches(0.6), Inches(1.3), Inches(8.8), Inches(4.0))

    set_speaker_notes(s7, "Perhatikan audit khusus Rule R4: Rule R4 (IF prasyarat_lulus THEN perlu_konsultasi) berpotensi firing simultan dengan R3 (boleh_ambil). Kami tidak mengubah aturan dosen, melainkan menetapkan hierarki transparan: BOLEH MENGAMBIL adalah rekomendasi utama, dan firing R4 dicatat sebagai jejak audit.")

    # =========================================================
    # SLIDE 8: FORWARD CHAINING & RULE TRACE
    # =========================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, "Metode Forward Chaining (Data-Driven)")

    tb8 = s8.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(8.4), Inches(4.0))
    tf8 = tb8.text_frame
    tf8.word_wrap = True

    p8_1 = tf8.paragraphs[0]
    p8_1.text = "Prinsip Kerja Forward Chaining:"
    p8_1.font.bold = True
    p8_1.font.size = Pt(13)
    p8_1.font.color.rgb = PRIMARY

    p8_2 = tf8.add_paragraph()
    p8_2.text = "1. Menerima input himpunan fakta profil mahasiswa saat ini.\n2. Mengiterasi rules: R1, R2, R3, R4.\n3. Jika IF-premis terpenuhi dan fakta baru belum ada, tambahkan ke fakta (firing).\n4. Catat urutan firing ke dalam Rule Trace untuk transparansi akuntabilitas."
    p8_2.font.size = Pt(11.5)
    p8_2.font.color.rgb = TEXT_DARK
    p8_2.space_after = Pt(12)

    p8_3 = tf8.add_paragraph()
    p8_3.text = "Contoh Rule Trace Riil:"
    p8_3.font.bold = True
    p8_3.font.size = Pt(12)
    p8_3.font.color.rgb = SECONDARY

    p8_4 = tf8.add_paragraph()
    p8_4.text = "• Langkah 1: R1 Fired -> [prasyarat_lulus, ipk_memadai] -> menghasilkan 'syarat_akademik_ok'\n• Langkah 2: R2 Fired -> [semester_sesuai, tidak_bentrok] -> menghasilkan 'jadwal_ok'\n• Langkah 3: R3 Fired -> [syarat_akademik_ok, jadwal_ok, sks_mencukupi] -> menghasilkan 'boleh_ambil'\n• Langkah 4: R4 Fired -> [prasyarat_lulus] -> menghasilkan 'perlu_konsultasi'"
    p8_4.font.size = Pt(10.5)
    p8_4.font.color.rgb = RGBColor(0x04, 0x78, 0x57)

    set_speaker_notes(s8, "Forward Chaining bekerja maju secara data-driven. Begitu seluruh fakta diinputkan, sistem mengaktifkan R1 dan R2, lalu R3 menghasilkan goal 'boleh_ambil', serta R4 mencatat mediasi.")

    # =========================================================
    # SLIDE 9: BACKWARD CHAINING (GOAL-DRIVEN)
    # =========================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, "Metode Backward Chaining (Goal-Driven)")

    img_fb_p = os.path.join(SCREENSHOTS_DIR, "04_FORWARD_BACKWARD", "04_forward_backward_trace_log.png")
    if os.path.exists(img_fb_p):
        s9.shapes.add_picture(img_fb_p, Inches(0.8), Inches(1.3), Inches(8.4), Inches(4.0))

    set_speaker_notes(s9, "Backward Chaining membuktikan apakah goal 'boleh_ambil' tercapai. Sistem menelusuri R3, lalu mengecek subgoal syarat_akademik_ok melalui R1, jadwal_ok melalui R2, dan sks_mencukupi secara rekursif.")

    # =========================================================
    # SLIDE 10: PROTOTYPE INTERAKTIF GRADIO
    # =========================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, "Prototype Interaktif Berbasis Gradio")

    img_proto_p = os.path.join(SCREENSHOTS_DIR, "05_PROTOTYPE", "05_gradio_ui_boleh_ambil.png")
    if os.path.exists(img_proto_p):
        s10.shapes.add_picture(img_proto_p, Inches(0.8), Inches(1.3), Inches(8.4), Inches(4.0))

    set_speaker_notes(s10, "Antarmuka Gradio dibuat modern dan ramah pengguna dengan tombol preset uji cepat, checkbox fakta, banner status berwarna, tab rule trace, serta pohon pembuktian backward chaining.")

    # =========================================================
    # SLIDE 11: HASIL PENGUJIAN 10 TEST CASES & EVALUASI
    # =========================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_header(s11, "Hasil Pengujian Sistem (10 Test Cases) & Evaluasi")

    img_test_p = os.path.join(SCREENSHOTS_DIR, "06_TESTING", "06_test_cases_evaluation_accuracy.png")
    if os.path.exists(img_test_p):
        s11.shapes.add_picture(img_test_p, Inches(0.8), Inches(1.3), Inches(8.4), Inches(4.0))

    set_speaker_notes(s11, "Pengujian mencakup 10 skenario komprehensif: sukses normal, kegagalan tunggal, kegagalan ganda, audit R4, dan input kosong. Seluruh 10 test case menghasilkan status PASS dengan tingkat kesesuaian 100%.")

    # =========================================================
    # SLIDE 12: KESIMPULAN & SARAN PENGEMBANGAN
    # =========================================================
    s12 = prs.slides.add_slide(blank_layout)
    add_header(s12, "Kesimpulan & Rencana Pengembangan Masa Depan")

    box_c = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(4.0), Inches(3.8))
    box_c.fill.solid()
    box_c.fill.fore_color.rgb = RGBColor(0xEE, 0xF2, 0xFF)
    box_c.line.color.rgb = SECONDARY
    tf_c = box_c.text_frame
    tf_c.word_wrap = True
    pc1 = tf_c.paragraphs[0]
    pc1.text = "KESIMPULAN UTAMA"
    pc1.font.bold = True
    pc1.font.size = Pt(13)
    pc1.font.color.rgb = PRIMARY
    pc2 = tf_c.add_paragraph()
    pc2.space_before = Pt(8)
    pc2.text = "1. Knowledge-Based System berhasil memodelkan aturan kelayakan rencana studi mahasiswa secara akurat.\n2. Forward dan Backward Chaining memberikan hasil 100% konsisten.\n3. Audit logika R4 terbukti berhasil diselesaikan dengan hierarki keputusan.\n4. Prototype Gradio sukses memberikan antarmuka praktis dan transparan."
    pc2.font.size = Pt(10.5)
    pc2.font.color.rgb = TEXT_DARK

    box_s = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.2), Inches(1.4), Inches(4.0), Inches(3.8))
    box_s.fill.solid()
    box_s.fill.fore_color.rgb = RGBColor(0xEC, 0xFD, 0xF5)
    box_s.line.color.rgb = ACCENT
    tf_s = box_s.text_frame
    tf_s.word_wrap = True
    ps1 = tf_s.paragraphs[0]
    ps1.text = "SARAN PENGEMBANGAN"
    ps1.font.bold = True
    ps1.font.size = Pt(13)
    ps1.font.color.rgb = RGBColor(0x04, 0x78, 0x57)
    ps2 = tf_s.add_paragraph()
    ps2.space_before = Pt(8)
    ps2.text = "1. Integrasi Fuzzy Logic untuk mengolah angka IPK riil dan sisa SKS secara kontinu.\n2. Koneksi langsung ke REST API SIAKAD kampus untuk auto-retrieval data mahasiswa.\n3. Fitur optimasi penjadwalan multi-mata kuliah bebas bentrok secara otomatis menggunakan algoritma pencarian (Search/CSP)."
    ps2.font.size = Pt(10.5)
    ps2.font.color.rgb = TEXT_DARK

    set_speaker_notes(s12, "Demikian presentasi dari kelompok kami. Sistem terbukti handal, akurat, dan transparan dalam merekomendasikan rencana studi mahasiswa. Kami siap menerima pertanyaan atau masukan dari Bapak/Ibu Dosen penguji. Terima kasih.")

    prs.save(OUTPUT_PPTX)
    print("Saved Presentation:", OUTPUT_PPTX)

if __name__ == "__main__":
    build_presentation()
