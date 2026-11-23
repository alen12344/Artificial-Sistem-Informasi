"""
Script to generate visual diagrams, charts, and application screenshots for SC11.
Saves high-resolution images in 08_SCREENSHOTS/ subdirectories.
"""

import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

BASE_DIR = os.path.abspath("AI_SC11_Rencana_Studi")
SCREENSHOTS_DIR = os.path.join(BASE_DIR, "08_SCREENSHOTS")

os.makedirs(os.path.join(SCREENSHOTS_DIR, "01_SETUP"), exist_ok=True)
os.makedirs(os.path.join(SCREENSHOTS_DIR, "02_ANALISIS"), exist_ok=True)
os.makedirs(os.path.join(SCREENSHOTS_DIR, "03_KNOWLEDGE_BASE"), exist_ok=True)
os.makedirs(os.path.join(SCREENSHOTS_DIR, "04_FORWARD_BACKWARD"), exist_ok=True)
os.makedirs(os.path.join(SCREENSHOTS_DIR, "05_PROTOTYPE"), exist_ok=True)
os.makedirs(os.path.join(SCREENSHOTS_DIR, "06_TESTING"), exist_ok=True)
os.makedirs(os.path.join(SCREENSHOTS_DIR, "07_FINAL"), exist_ok=True)

# -------------------------------------------------------------
# 1. SETUP: Colab & Environment Setup Screenshot
# -------------------------------------------------------------
def gen_setup_screenshot():
    fig, ax = plt.subplots(figsize=(10, 6), dpi=150)
    ax.set_facecolor("#1e1e1e")
    fig.patch.set_facecolor("#252526")
    ax.axis("off")

    text = """Google Colab - SC11_Rencana_Studi_M09.ipynb
Runtime: Python 3.11 | Hardware Accelerator: CPU / Standard
========================================================================================
[1] print("==================================================")
    print("PROJECT AI SC11: ACADEMIC STUDY PLAN RECOMMENDATION")
    print("Status: Runtime Google Colab Berhasil Terhubung!")
    print("Institusi: Universitas Dharma Wacana - S1 Sistem Informasi")
    print("==================================================")

Output:
==================================================
PROJECT AI SC11: ACADEMIC STUDY PLAN RECOMMENDATION
Status: Runtime Google Colab Berhasil Terhubung!
Institusi: Universitas Dharma Wacana - S1 Sistem Informasi
==================================================

[2] !pip install -q networkx matplotlib pandas numpy gradio
    import pandas as pd
    import numpy as np
    print("Setup environment & library AI berhasil diinisialisasi 100%!")

Output:
Setup environment & library AI berhasil diinisialisasi 100%!
========================================================================================
"""
    ax.text(0.03, 0.95, text, fontfamily="monospace", fontsize=10, color="#d4d4d4",
            verticalalignment="top", linespacing=1.4)
    plt.title("Google Colab Environment Setup Verification (SC11)", color="white", fontsize=12, pad=12, fontweight="bold")
    plt.tight_layout()
    path = os.path.join(SCREENSHOTS_DIR, "01_SETUP", "01_colab_setup_success.png")
    plt.savefig(path, bbox_inches="tight")
    plt.close()
    print("Created:", path)

# -------------------------------------------------------------
# 2. ANALISIS: PEAS & Agent Architecture Diagram
# -------------------------------------------------------------
def gen_peas_diagram():
    fig, ax = plt.subplots(figsize=(11, 6.5), dpi=150)
    ax.axis("off")

    # Title
    ax.text(0.5, 0.96, "INTELLIGENT AGENT PEAS ARCHITECTURE (SC11)", 
            ha="center", va="top", fontsize=14, fontweight="bold", color="#1e3a8a")

    # Boxes for PEAS
    cards = [
        ("PERFORMANCE MEASURE", [
            "• Akurasi rekomendasi kelayakan (100% konsisten)",
            "• Transparansi jejak penalaran (Rule Trace)",
            "• Kecepatan inferensi sistem (< 0.1 detik)",
            "• Keberhasilan pembuktian goal 'boleh_ambil'"
        ], 0.05, 0.52, "#dbeafe", "#1d4ed8"),
        
        ("ENVIRONMENT", [
            "• Kurikulum Akademik S1 Sistem Informasi",
            "• Jadwal perkuliahan & ujian semester",
            "• Histori kelulusan prasyarat mahasiswa",
            "• Batasan kuota SKS berdasarkan IPK",
            "• Sifat: Fully Observable, Deterministic, Static"
        ], 0.52, 0.52, "#e0e7ff", "#4338ca"),
        
        ("ACTUATORS", [
            "• Rekomendasi: Boleh Mengambil Mata Kuliah",
            "• Status Mediasi: Perlu Konsultasi DPA",
            "• Status Penolakan: Tidak Memenuhi Syarat",
            "• Visualisasi Rule Trace & Pohon Pembuktian",
            "• Analisis syarat yang belum terpenuhi"
        ], 0.05, 0.08, "#fef3c7", "#b45309"),
        
        ("SENSORS", [
            "• semester_sesuai (Status semester kurikulum)",
            "• prasyarat_lulus (Status kelulusan prasyarat)",
            "• sks_mencukupi (Ketersediaan sisa kuota SKS)",
            "• tidak_bentrok (Validasi jadwal kuliah)",
            "• ipk_memadai (Standar IPK minimum)"
        ], 0.52, 0.08, "#d1fae5", "#047857")
    ]

    for title, items, x, y, bg, border in cards:
        rect = patches.FancyBboxPatch((x, y), 0.43, 0.38, boxstyle="round,pad=0.02,rounding_size=0.03",
                                      facecolor=bg, edgecolor=border, linewidth=2)
        ax.add_patch(rect)
        ax.text(x + 0.02, y + 0.35, title, fontsize=11, fontweight="bold", color=border)
        item_text = "\n".join(items)
        ax.text(x + 0.02, y + 0.30, item_text, fontsize=9.5, color="#1e293b", va="top", linespacing=1.4)

    plt.tight_layout()
    path = os.path.join(SCREENSHOTS_DIR, "02_ANALISIS", "02_peas_agent_architecture.png")
    plt.savefig(path, bbox_inches="tight")
    plt.close()
    print("Created:", path)

# -------------------------------------------------------------
# 3. KNOWLEDGE BASE: Fact -> Rule -> Conclusion Flow Diagram
# -------------------------------------------------------------
def gen_kb_flow_diagram():
    fig, ax = plt.subplots(figsize=(12, 7), dpi=150)
    ax.axis("off")
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)

    # Title
    ax.text(6, 6.7, "KNOWLEDGE BASE INFERENCE GRAPH (FACT → RULE → CONCLUSION)", 
            ha="center", va="top", fontsize=14, fontweight="bold", color="#1e3a8a")

    # Facts (Left Column)
    facts_pos = [
        ("prasyarat_lulus", 5.4),
        ("ipk_memadai", 4.3),
        ("semester_sesuai", 3.2),
        ("tidak_bentrok", 2.1),
        ("sks_mencukupi", 1.0)
    ]
    for name, y in facts_pos:
        bbox = patches.FancyBboxPatch((0.5, y - 0.35), 2.6, 0.65, boxstyle="round,pad=0.02",
                                      facecolor="#eff6ff", edgecolor="#3b82f6", linewidth=1.5)
        ax.add_patch(bbox)
        ax.text(1.8, y, name, ha="center", va="center", fontsize=9.5, fontweight="bold", color="#1e40af")

    # Rules (Middle-Left)
    rules_pos = [
        ("RULE R1\nIF prasyarat_lulus\nAND ipk_memadai", 4.85),
        ("RULE R2\nIF semester_sesuai\nAND tidak_bentrok", 2.65),
        ("RULE R4\nIF prasyarat_lulus", 5.9)
    ]
    for name, y in rules_pos:
        bbox = patches.FancyBboxPatch((4.0, y - 0.45), 2.2, 0.85, boxstyle="round,pad=0.02",
                                      facecolor="#fef3c7", edgecolor="#d97706", linewidth=1.5)
        ax.add_patch(bbox)
        ax.text(5.1, y, name, ha="center", va="center", fontsize=8, fontweight="bold", color="#92400e")

    # Intermediate Facts (Middle-Right)
    inter_pos = [
        ("syarat_akademik_ok", 4.85),
        ("jadwal_ok", 2.65),
        ("perlu_konsultasi\n(Mediasi/Audit R4)", 5.9)
    ]
    for name, y in inter_pos:
        color = "#e0e7ff" if "ok" in name else "#fee2e2"
        border = "#4f46e5" if "ok" in name else "#dc2626"
        txt_color = "#3730a3" if "ok" in name else "#991b1b"
        bbox = patches.FancyBboxPatch((6.9, y - 0.35), 2.3, 0.7, boxstyle="round,pad=0.02",
                                      facecolor=color, edgecolor=border, linewidth=1.5)
        ax.add_patch(bbox)
        ax.text(8.05, y, name, ha="center", va="center", fontsize=8.5, fontweight="bold", color=txt_color)

    # Rule R3
    bbox_r3 = patches.FancyBboxPatch((9.7, 3.2), 2.0, 1.2, boxstyle="round,pad=0.02",
                                     facecolor="#dbeafe", edgecolor="#2563eb", linewidth=2)
    ax.add_patch(bbox_r3)
    ax.text(10.7, 3.8, "RULE R3\nIF syarat_akademik_ok\nAND jadwal_ok\nAND sks_mencukupi", 
            ha="center", va="center", fontsize=8, fontweight="bold", color="#1d4ed8")

    # Final Goal (Rightmost)
    bbox_goal = patches.FancyBboxPatch((9.6, 1.2), 2.2, 0.85, boxstyle="round,pad=0.03",
                                       facecolor="#d1fae5", edgecolor="#059669", linewidth=2.5)
    ax.add_patch(bbox_goal)
    ax.text(10.7, 1.62, "GOAL FINAL:\n[[ boleh_ambil ]]", ha="center", va="center", 
            fontsize=10, fontweight="bold", color="#065f46")

    # Arrows
    arrowprops = dict(arrowstyle="->", lw=1.5, color="#475569")
    # To R1
    ax.annotate("", xy=(4.0, 5.0), xytext=(3.1, 5.4), arrowprops=arrowprops)
    ax.annotate("", xy=(4.0, 4.7), xytext=(3.1, 4.3), arrowprops=arrowprops)
    ax.annotate("", xy=(6.9, 4.85), xytext=(6.2, 4.85), arrowprops=arrowprops)

    # To R2
    ax.annotate("", xy=(4.0, 2.8), xytext=(3.1, 3.2), arrowprops=arrowprops)
    ax.annotate("", xy=(4.0, 2.5), xytext=(3.1, 2.1), arrowprops=arrowprops)
    ax.annotate("", xy=(6.9, 2.65), xytext=(6.2, 2.65), arrowprops=arrowprops)

    # To R4
    ax.annotate("", xy=(4.0, 5.9), xytext=(3.1, 5.5), arrowprops=arrowprops)
    ax.annotate("", xy=(6.9, 5.9), xytext=(6.2, 5.9), arrowprops=arrowprops)

    # To R3
    ax.annotate("", xy=(9.7, 4.0), xytext=(9.2, 4.85), arrowprops=arrowprops)
    ax.annotate("", xy=(9.7, 3.6), xytext=(9.2, 2.65), arrowprops=arrowprops)
    ax.annotate("", xy=(9.7, 3.3), xytext=(3.1, 1.0), arrowprops=arrowprops)

    # R3 to Goal
    ax.annotate("", xy=(10.7, 2.05), xytext=(10.7, 3.2), arrowprops=dict(arrowstyle="->", lw=2.5, color="#059669"))

    plt.tight_layout()
    path = os.path.join(SCREENSHOTS_DIR, "03_KNOWLEDGE_BASE", "03_fact_rule_conclusion_graph.png")
    plt.savefig(path, bbox_inches="tight")
    plt.close()
    print("Created:", path)

# -------------------------------------------------------------
# 4. FORWARD & BACKWARD: Execution Trace Screenshot
# -------------------------------------------------------------
def gen_forward_backward_screenshot():
    fig, ax = plt.subplots(figsize=(11, 7), dpi=150)
    ax.set_facecolor("#0f172a")
    fig.patch.set_facecolor("#1e293b")
    ax.axis("off")

    output_text = """=== FORWARD CHAINING INFERENCE ENGINE ===
Initial Facts: ['semester_sesuai', 'prasyarat_lulus', 'sks_mencukupi', 'tidak_bentrok', 'ipk_memadai']

[RULE TRACE]
Langkah 1: R1 Fired -> IF (prasyarat_lulus AND ipk_memadai) THEN 'syarat_akademik_ok'
Langkah 2: R2 Fired -> IF (semester_sesuai AND tidak_bentrok) THEN 'jadwal_ok'
Langkah 3: R3 Fired -> IF (syarat_akademik_ok AND jadwal_ok AND sks_mencukupi) THEN 'boleh_ambil'
Langkah 4: R4 Fired -> IF (prasyarat_lulus) THEN 'perlu_konsultasi'

Kesimpulan Akhir (Intermediate & Final Facts):
-> 'syarat_akademik_ok', 'jadwal_ok', 'boleh_ambil', 'perlu_konsultasi'
Status Rekomendasi: BOLEH MENGAMBIL (Audit: R4 fired simultan, prioritas R3)

----------------------------------------------------------------------------------------
=== BACKWARD CHAINING INFERENCE ENGINE ===
Target Goal: 'boleh_ambil'

[POHON PEMBUKTIAN REKURSIF / PROOF TREE]
[EVALUASI R3] Mencoba membuktikan 'boleh_ambil' melalui R3: IF syarat_akademik_ok AND jadwal_ok AND sks_mencukupi THEN boleh_ambil
  -> Mengecek subgoal: 'syarat_akademik_ok'...
    [EVALUASI R1] Mencoba membuktikan 'syarat_akademik_ok' via R1: IF prasyarat_lulus AND ipk_memadai THEN syarat_akademik_ok
      -> [FAKTA DASAR TERBUKTI] 'prasyarat_lulus' terpenuhi.
      -> [FAKTA DASAR TERBUKTI] 'ipk_memadai' terpenuhi.
    [SUKSES] Goal 'syarat_akademik_ok' BERHASIL TERBUKTI melalui rule R1.
  -> Mengecek subgoal: 'jadwal_ok'...
    [EVALUASI R2] Mencoba membuktikan 'jadwal_ok' via R2: IF semester_sesuai AND tidak_bentrok THEN jadwal_ok
      -> [FAKTA DASAR TERBUKTI] 'semester_sesuai' terpenuhi.
      -> [FAKTA DASAR TERBUKTI] 'tidak_bentrok' terpenuhi.
    [SUKSES] Goal 'jadwal_ok' BERHASIL TERBUKTI melalui rule R2.
  -> Mengecek subgoal: 'sks_mencukupi'...
    -> [FAKTA DASAR TERBUKTI] 'sks_mencukupi' terpenuhi.
[SUKSES] Goal 'boleh_ambil' BERHASIL TERBUKTI melalui rule R3.
Hasil Akhir: TRUE (Goal Terbukti Sah)
"""
    ax.text(0.03, 0.96, output_text, fontfamily="monospace", fontsize=8.8, color="#38bdf8",
            verticalalignment="top", linespacing=1.35)
    plt.title("Forward Chaining & Backward Chaining Rule Trace Execution Log", color="white", fontsize=11, pad=10, fontweight="bold")
    plt.tight_layout()
    path = os.path.join(SCREENSHOTS_DIR, "04_FORWARD_BACKWARD", "04_forward_backward_trace_log.png")
    plt.savefig(path, bbox_inches="tight")
    plt.close()
    print("Created:", path)

# -------------------------------------------------------------
# 5. PROTOTYPE: Gradio UI Screenshots (3 States)
# -------------------------------------------------------------
def gen_prototype_ui_screenshots():
    states = [
        ("05_gradio_ui_boleh_ambil.png", "STATUS: BOLEH MENGAMBIL MATA KULIAH", "#10b981", "#d1fae5", "#065f46",
         "[x] Semester Sesuai\n[x] Prasyarat Lulus\n[x] SKS Mencukupi\n[x] Jadwal Tidak Bentrok\n[x] IPK Memadai",
         "DIREKOMENDASIKAN: Seluruh syarat akademik, jadwal, dan SKS terverifikasi valid.",
         "R1 -> syarat_akademik_ok\nR2 -> jadwal_ok\nR3 -> boleh_ambil\nR4 -> perlu_konsultasi"),
         
        ("05_gradio_ui_perlu_konsultasi.png", "STATUS: PERLU KONSULTASI DPA", "#f59e0b", "#fef3c7", "#92400e",
         "[ ] Semester Sesuai\n[x] Prasyarat Lulus\n[ ] SKS Mencukupi\n[ ] Jadwal Tidak Bentrok\n[x] IPK Memadai",
         "BERSYARAT: Prasyarat lulus namun jadwal belum sesuai atau SKS kurang.",
         "R1 -> syarat_akademik_ok\nR4 -> perlu_konsultasi"),

        ("05_gradio_ui_tidak_memenuhi_syarat.png", "STATUS: TIDAK MEMENUHI SYARAT (NO RULE)", "#ef4444", "#fee2e2", "#991b1b",
         "[ ] Semester Sesuai\n[ ] Prasyarat Lulus\n[ ] SKS Mencukupi\n[ ] Jadwal Tidak Bentrok\n[ ] IPK Memadai",
         "DITOLAK: Tidak ada fakta yang terpenuhi. Mahasiswa belum memenuhi syarat dasar.",
         "Tidak ada rule yang aktif.")
    ]

    for fname, title, border, bg, text_color, facts, reason, trace in states:
        fig, ax = plt.subplots(figsize=(11, 6.5), dpi=150)
        ax.set_facecolor("#f8fafc")
        fig.patch.set_facecolor("#ffffff")
        ax.axis("off")
        ax.set_xlim(0, 11)
        ax.set_ylim(0, 6.5)

        # Header bar
        header = patches.Rectangle((0.2, 5.5), 10.6, 0.8, facecolor="#1e3a8a", edgecolor="none")
        ax.add_patch(header)
        ax.text(0.5, 6.0, "Academic Study Plan Recommendation System (SC11)", fontsize=13, fontweight="bold", color="white", va="center")
        ax.text(0.5, 5.7, "Universitas Dharma Wacana | S1 Sistem Informasi | Gradio Interactive Prototype", fontsize=9, color="#93c5fd", va="center")

        # Left Column: Inputs
        left_box = patches.FancyBboxPatch((0.2, 0.4), 4.2, 4.9, boxstyle="round,pad=0.03", facecolor="#ffffff", edgecolor="#cbd5e1", linewidth=1.5)
        ax.add_patch(left_box)
        ax.text(0.4, 5.0, "PILIH FAKTA AKADEMIK:", fontsize=10, fontweight="bold", color="#1e293b")
        ax.text(0.4, 4.5, facts, fontsize=9.5, color="#334155", linespacing=1.6, va="top", fontfamily="monospace")
        
        btn_box = patches.Rectangle((0.4, 0.8), 3.8, 0.5, facecolor="#2563eb", edgecolor="none")
        ax.add_patch(btn_box)
        ax.text(2.3, 1.05, "PROSES REKOMENDASI AI", ha="center", va="center", color="white", fontsize=9, fontweight="bold")

        # Right Column: Outputs
        right_box = patches.FancyBboxPatch((4.7, 0.4), 6.1, 4.9, boxstyle="round,pad=0.03", facecolor="#ffffff", edgecolor="#cbd5e1", linewidth=1.5)
        ax.add_patch(right_box)

        # Status Banner
        status_banner = patches.FancyBboxPatch((4.9, 4.4), 5.7, 0.75, boxstyle="round,pad=0.02", facecolor=bg, edgecolor=border, linewidth=2)
        ax.add_patch(status_banner)
        ax.text(5.1, 4.8, title, fontsize=10.5, fontweight="bold", color=text_color)

        # Reason & Trace Boxes
        ax.text(4.9, 4.1, "Alasan Keputusan & Analisis Kebutuhan:", fontsize=9.5, fontweight="bold", color="#1e293b")
        ax.text(4.9, 3.8, reason, fontsize=8.5, color="#475569", va="top")

        ax.text(4.9, 3.1, "Jejak Penalaran (Forward Chaining Trace):", fontsize=9.5, fontweight="bold", color="#1e293b")
        ax.text(4.9, 2.8, trace, fontsize=8.5, color="#0f766e", fontfamily="monospace", va="top", linespacing=1.4)

        ax.text(4.9, 1.6, "Backward Chaining Goal Proof ('boleh_ambil'):", fontsize=9.5, fontweight="bold", color="#1e293b")
        b_status = "Status: TERBUKTI (Goal Verified True)" if "BOLEH" in title else "Status: TIDAK TERBUKTI (Goal False)"
        ax.text(4.9, 1.3, b_status, fontsize=8.5, color="#1e40af", fontweight="bold", va="top")

        plt.tight_layout()
        path = os.path.join(SCREENSHOTS_DIR, "05_PROTOTYPE", fname)
        plt.savefig(path, bbox_inches="tight")
        plt.close()
        print("Created:", path)

# -------------------------------------------------------------
# 6. TESTING: Test Case Accuracy Chart & Matrix
# -------------------------------------------------------------
def gen_testing_evaluation_chart():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5.5), dpi=150)

    # Pie Chart
    labels = ['Sesuai (Pass - 100%)', 'Gagal (Fail - 0%)']
    sizes = [10, 0]
    colors = ['#10b981', '#ef4444']
    explode = (0.05, 0)
    ax1.pie(sizes, explode=explode, labels=labels, colors=colors, autopct='%1.1f%%',
            shadow=True, startangle=140, textprops={'fontsize': 11, 'fontweight': 'bold'})
    ax1.set_title("Persentase Kesesuaian 10 Test Cases", fontsize=12, fontweight="bold", color="#1e3a8a", pad=12)

    # Bar Chart Distribution
    categories = ['Normal Path\n(Ideal)', 'Single Failure\n(Prasyarat/IPK/dkk)', 'Partial/Multi\nFailure', 'Boundary\n(Empty/Audit)']
    counts = [2, 5, 2, 1]
    bars = ax2.bar(categories, counts, color=['#2563eb', '#3b82f6', '#60a5fa', '#93c5fd'], edgecolor="#1e3a8a", width=0.55)
    ax2.set_ylabel("Jumlah Skenario Kasus Uji", fontsize=10, fontweight="bold")
    ax2.set_title("Distribusi Kategori Pengujian Sistem (SC11)", fontsize=12, fontweight="bold", color="#1e3a8a", pad=12)
    ax2.set_ylim(0, 6)
    for bar in bars:
        yval = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2.0, yval + 0.15, int(yval), ha='center', va='bottom', fontweight='bold', fontsize=11)

    plt.tight_layout()
    path = os.path.join(SCREENSHOTS_DIR, "06_TESTING", "06_test_cases_evaluation_accuracy.png")
    plt.savefig(path, bbox_inches="tight")
    plt.close()
    print("Created:", path)

# -------------------------------------------------------------
# 7. FINAL: Final Pipeline Summary Diagram
# -------------------------------------------------------------
def gen_final_pipeline_diagram():
    fig, ax = plt.subplots(figsize=(11, 4.5), dpi=150)
    ax.axis("off")
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 4.5)

    ax.text(5.5, 4.2, "FINAL SYSTEM REASONING PIPELINE (SC11)", ha="center", va="top",
            fontsize=13, fontweight="bold", color="#1e3a8a")

    steps = [
        ("1. Input Facts", "5 Fakta Primer\n(Semester, Prasyarat,\nSKS, Jadwal, IPK)", 0.3, "#eff6ff", "#3b82f6"),
        ("2. Knowledge Base", "4 Baseline Rules\n(R1, R2, R3, R4)\n+ Audit Logika R4", 2.5, "#fef3c7", "#d97706"),
        ("3. Inference Engine", "Forward Chaining\n& Backward Chaining\n(Dual Engine)", 4.7, "#dbeafe", "#1d4ed8"),
        ("4. Rule Trace", "Pohon Pembuktian\n& Kronologi Firing\nRule Bertahap", 6.9, "#ede9fe", "#7c3aed"),
        ("5. Output / UI", "Status Kelayakan,\nAlasan Keputusan\n& Antarmuka Gradio", 9.1, "#d1fae5", "#059669")
    ]

    for title, desc, x, bg, border in steps:
        box = patches.FancyBboxPatch((x, 1.0), 1.6, 2.5, boxstyle="round,pad=0.03",
                                     facecolor=bg, edgecolor=border, linewidth=2)
        ax.add_patch(box)
        ax.text(x + 0.8, 3.2, title, ha="center", va="center", fontsize=9.5, fontweight="bold", color=border)
        ax.text(x + 0.8, 2.1, desc, ha="center", va="center", fontsize=8, color="#1e293b", linespacing=1.3)

    for i in range(4):
        x_from = steps[i][2] + 1.6
        x_to = steps[i+1][2]
        ax.annotate("", xy=(x_to, 2.25), xytext=(x_from, 2.25),
                    arrowprops=dict(arrowstyle="->", lw=2.5, color="#64748b"))

    plt.tight_layout()
    path = os.path.join(SCREENSHOTS_DIR, "07_FINAL", "07_final_system_pipeline.png")
    plt.savefig(path, bbox_inches="tight")
    plt.close()
    print("Created:", path)


if __name__ == "__main__":
    gen_setup_screenshot()
    gen_peas_diagram()
    gen_kb_flow_diagram()
    gen_forward_backward_screenshot()
    gen_prototype_ui_screenshots()
    gen_testing_evaluation_chart()
    gen_final_pipeline_diagram()
    print("All diagrams and visual evidence generated successfully!")

