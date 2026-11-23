# pyright: reportMissingImports=false
# type: ignore
"""
Academic Study Plan Recommendation System (SC11)
Interactive Prototype Application (Gradio Web UI)

Institusi: Universitas Dharma Wacana
Program Studi: S1 Sistem Informasi
Mata Kuliah: Artificial Intelligence
"""

import os
import sys

# Tambahkan path lokal agar module dapat di-import
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.append(current_dir)

try:
    from academic_advisor import (
        PRIMARY_FACTS,
        FACT_DESCRIPTIONS,
        BASELINE_RULES,
        generate_recommendation,
        forward_chaining,
        backward_chaining
    )
except ImportError:
    from .academic_advisor import (
        PRIMARY_FACTS,
        FACT_DESCRIPTIONS,
        BASELINE_RULES,
        generate_recommendation,
        forward_chaining,
        backward_chaining
    )


def process_ui_recommendation(selected_facts):
    """
    Fungsi penghubung antara form input Gradio dengan AI Inference Engine.
    """
    if selected_facts is None:
        selected_facts = []

    res = generate_recommendation(selected_facts)

    # 1. Format Banner Status Keputusan
    status = res["status"]
    if status == "BOLEH MENGAMBIL":
        status_html = f"""
        <div style="background-color: #d1fae5; border-left: 6px solid #10b981; padding: 16px; border-radius: 8px; margin-bottom: 16px;">
            <h3 style="color: #065f46; margin: 0 0 8px 0; font-size: 1.25rem;">STATUS: BOLEH MENGAMBIL MATA KULIAH</h3>
            <p style="color: #047857; margin: 0; font-weight: 500;">{res['rekomendasi_utama']}</p>
        </div>
        """
    elif status == "PERLU KONSULTASI DPA":
        status_html = f"""
        <div style="background-color: #fef3c7; border-left: 6px solid #f59e0b; padding: 16px; border-radius: 8px; margin-bottom: 16px;">
            <h3 style="color: #92400e; margin: 0 0 8px 0; font-size: 1.25rem;">STATUS: PERLU KONSULTASI DPA</h3>
            <p style="color: #b45309; margin: 0; font-weight: 500;">{res['rekomendasi_utama']}</p>
        </div>
        """
    else:
        status_html = f"""
        <div style="background-color: #fee2e2; border-left: 6px solid #ef4444; padding: 16px; border-radius: 8px; margin-bottom: 16px;">
            <h3 style="color: #991b1b; margin: 0 0 8px 0; font-size: 1.25rem;">STATUS: TIDAK MEMENUHI SYARAT</h3>
            <p style="color: #b91c1c; margin: 0; font-weight: 500;">{res['rekomendasi_utama']}</p>
        </div>
        """

    # 2. Format Alasan dan Analisis Fakta
    missing_desc = [f"- {f} ({FACT_DESCRIPTIONS.get(f, '')})" for f in res['missing_facts']]
    missing_text = "\n".join(missing_desc) if missing_desc else "Semua fakta kelayakan terpenuhi."
    
    alasan_output = f"""[RINGKASAN KEPUTUSAN]
{res['alasan']}

[FAKTA INPUT TERPILIH ({len(selected_facts)}/5)]
{', '.join(selected_facts) if selected_facts else 'Tidak ada fakta yang dipilih.'}

[FAKTA YANG BELUM TERPENUHI ({len(res['missing_facts'])}/5)]
{missing_text}
"""
    if res["r4_conflict_note"]:
        alasan_output += f"\n\n{res['r4_conflict_note']}"

    # 3. Format Rule Trace Forward Chaining
    fired_summary = []
    if res["fired_rules"]:
        for r in res["fired_rules"]:
            fired_summary.append(f"• Rule {r['rule_id']}: IF ({' AND '.join(r['conditions'])}) THEN '{r['conclusion']}'")
    else:
        fired_summary.append("• Tidak ada rule yang aktif.")
    
    forward_output = f"""{res['rule_trace_text']}

KESIMPULAN AKHIR (INTERMEDIATE & GOAL FACTS):
{', '.join(res['conclusions']) if res['conclusions'] else 'Tidak ada kesimpulan baru.'}
"""

    # 4. Format Backward Chaining Proof
    backward_res = res["backward_boleh_ambil"]
    backward_text = f"""TARGET GOAL: 'boleh_ambil'
STATUS PEMBUKTIAN: {'TERBUKTI (TRUE)' if backward_res['terbukti'] else 'TIDAK TERBUKTI (FALSE)'}

=== JEJAK PEMBUKTIAN POHON SUBGOAL (BACKWARD PROOF TREE) ===
""" + "\n".join(backward_res["proof"])

    return status_html, alasan_output, forward_output, backward_text


def create_ui():
    """
    Membuat antarmuka interaktif Gradio dengan desain modern, responsif, dan akademis.
    """
    try:
        import gradio as gr  # type: ignore
    except ImportError:
        print("\n" + "="*70)
        print("PEMBERITAHUAN SISTEM GRADIO:")
        print("Library 'gradio' belum terpasang di Python lokal Anda.")
        print("Untuk menjalankan antarmuka web di laptop, silakan jalankan:")
        print("    pip install gradio")
        print("Atau buka dan jalankan di Google Colab (library otomatis terpasang):")
        print("    AI_SC11_Rencana_Studi/06_NOTEBOOK/FINAL_SC11_Rencana_Studi.ipynb")
        print("="*70 + "\n")
        return None

    custom_theme = gr.themes.Soft(
        primary_hue="blue",
        secondary_hue="slate"
    )

    with gr.Blocks(title="SC11 - Academic Study Plan Recommendation System") as demo:
        gr.HTML("""
        <div style="background: linear-gradient(135deg, #1e3a8a 0%, #2563eb 100%); color: white; padding: 24px; border-radius: 12px; margin-bottom: 20px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);">
            <div style="display: flex; align-items: center; justify-content: space-between;">
                <div>
                    <h1 style="margin: 0; font-size: 1.8rem; font-weight: 700; color: #ffffff;">Academic Study Plan Recommendation System</h1>
                    <p style="margin: 6px 0 0 0; font-size: 1rem; color: #bfdbfe;">
                        Study Case 11 (SC11) - Sistem Rekomendasi Rencana Studi Mahasiswa Berbasis Knowledge-Based System
                    </p>
                    <p style="margin: 4px 0 0 0; font-size: 0.85rem; color: #93c5fd;">
                        Universitas Dharma Wacana | S1 Sistem Informasi | Artificial Intelligence
                    </p>
                </div>
            </div>
        </div>
        """)

        with gr.Row():
            # KOLOM KIRI: INPUT DATA AKADEMIK
            with gr.Column(scale=5):
                gr.Markdown("### Input Fakta Akademik Mahasiswa")
                gr.Markdown("Pilih kondisi akademik yang telah dipenuhi mahasiswa untuk mata kuliah yang akan diambil:")

                fact_checkboxes = gr.CheckboxGroup(
                    choices=[
                        ("Semester Sesuai dengan Mata Kuliah", "semester_sesuai"),
                        ("Lulus Semua Mata Kuliah Prasyarat", "prasyarat_lulus"),
                        ("Sisa Kuota SKS Semester Mencukupi", "sks_mencukupi"),
                        ("Jadwal Kuliah & Ujian Tidak Bentrok", "tidak_bentrok"),
                        ("IPK Mahasiswa Memadai (Memenuhi Standar)", "ipk_memadai"),
                    ],
                    value=["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"],
                    label="Daftar Fakta Akademik (Primary Facts)",
                    info="Centang fakta yang bernilai TRUE sesuai profil mahasiswa"
                )

                with gr.Row():
                    btn_recommend = gr.Button("Proses Rekomendasi AI", variant="primary", scale=2)
                    btn_clear = gr.Button("Reset Pilihan", scale=1)

                gr.Markdown("---")
                gr.Markdown("#### Preset Skenario Uji Cepat:")
                with gr.Row():
                    preset_1 = gr.Button("1. Lengkap (Boleh Ambil)", size="sm")
                    preset_2 = gr.Button("2. Prasyarat Gagal", size="sm")
                    preset_3 = gr.Button("3. Jadwal Bentrok", size="sm")
                    preset_4 = gr.Button("4. Butuh Konsultasi", size="sm")
                    preset_5 = gr.Button("5. Kosong / No Rule", size="sm")

                gr.Markdown("""
                <div style="font-size: 0.82rem; color: #64748b; margin-top: 15px;">
                    <strong>Baseline Rules (SC11):</strong><br>
                    • <b>R1:</b> IF prasyarat_lulus AND ipk_memadai THEN syarat_akademik_ok<br>
                    • <b>R2:</b> IF semester_sesuai AND tidak_bentrok THEN jadwal_ok<br>
                    • <b>R3:</b> IF syarat_akademik_ok AND jadwal_ok AND sks_mencukupi THEN boleh_ambil<br>
                    • <b>R4:</b> IF prasyarat_lulus THEN perlu_konsultasi
                </div>
                """)

            # KOLOM KANAN: HASIL DAN REASONING
            with gr.Column(scale=7):
                gr.Markdown("### Hasil Analisis & Rekomendasi")
                status_display = gr.HTML(label="Status Keputusan")
                
                with gr.Tabs():
                    with gr.TabItem("Ringkasan & Alasan"):
                        alasan_display = gr.Textbox(
                            label="Alasan Keputusan & Analisis Kebutuhan",
                            lines=10,
                            interactive=False
                        )
                    with gr.TabItem("Forward Chaining & Rule Trace"):
                        forward_display = gr.Textbox(
                            label="Jejak Penalaran Maju (Forward Chaining Trace)",
                            lines=12,
                            interactive=False
                        )
                    with gr.TabItem("Backward Chaining (Goal Proof)"):
                        backward_display = gr.Textbox(
                            label="Pembuktian Mundur Goal 'boleh_ambil' (Backward Chaining)",
                            lines=12,
                            interactive=False
                        )

        # EVENT HANDLERS
        btn_recommend.click(
            fn=process_ui_recommendation,
            inputs=[fact_checkboxes],
            outputs=[status_display, alasan_display, forward_display, backward_display]
        )

        btn_clear.click(
            fn=lambda: ([], "", "", "", ""),
            inputs=[],
            outputs=[fact_checkboxes, status_display, alasan_display, forward_display, backward_display]
        )

        preset_1.click(
            fn=lambda: ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"],
            inputs=[],
            outputs=[fact_checkboxes]
        ).then(
            fn=process_ui_recommendation,
            inputs=[fact_checkboxes],
            outputs=[status_display, alasan_display, forward_display, backward_display]
        )

        preset_2.click(
            fn=lambda: ["semester_sesuai", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"],
            inputs=[],
            outputs=[fact_checkboxes]
        ).then(
            fn=process_ui_recommendation,
            inputs=[fact_checkboxes],
            outputs=[status_display, alasan_display, forward_display, backward_display]
        )

        preset_3.click(
            fn=lambda: ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "ipk_memadai"],
            inputs=[],
            outputs=[fact_checkboxes]
        ).then(
            fn=process_ui_recommendation,
            inputs=[fact_checkboxes],
            outputs=[status_display, alasan_display, forward_display, backward_display]
        )

        preset_4.click(
            fn=lambda: ["prasyarat_lulus"],
            inputs=[],
            outputs=[fact_checkboxes]
        ).then(
            fn=process_ui_recommendation,
            inputs=[fact_checkboxes],
            outputs=[status_display, alasan_display, forward_display, backward_display]
        )

        preset_5.click(
            fn=lambda: [],
            inputs=[],
            outputs=[fact_checkboxes]
        ).then(
            fn=process_ui_recommendation,
            inputs=[fact_checkboxes],
            outputs=[status_display, alasan_display, forward_display, backward_display]
        )

        # Load awal otomatis
        demo.load(
            fn=process_ui_recommendation,
            inputs=[fact_checkboxes],
            outputs=[status_display, alasan_display, forward_display, backward_display]
        )

    return demo


if __name__ == "__main__":
    demo = create_ui()
    if demo is not None:
        print("Menjalankan antarmuka Gradio di http://127.0.0.1:7860...")
        demo.launch(server_name="127.0.0.1", server_port=7860, share=False)
    else:
        print("Aplikasi siap dijalankan di Google Colab atau setelah instalasi gradio.")

