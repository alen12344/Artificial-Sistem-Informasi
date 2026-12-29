# pyright: reportMissingImports=false
# type: ignore
"""
Academic Study Plan Recommendation System (SC11)
Interactive Prototype Application (Gradio Web UI - User Friendly Edition)

Institusi: Universitas Dharma Wacana
Program Studi: S1 Sistem Informasi
Mata Kuliah: Artificial Intelligence
"""

import os
import sys

# Tambahkan path lokal agar module dapat di-import
if "__file__" in globals():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    if current_dir not in sys.path:
        sys.path.append(current_dir)

try:
    from academic_advisor import (
        PRIMARY_FACTS,
        COURSE_CATALOG,
        COURSE_MAP,
        get_course_by_code,
        get_course_choices,
        evaluate_student_for_course,
        evaluate_all_courses,
    )
except ImportError:
    from .academic_advisor import (
        PRIMARY_FACTS,
        COURSE_CATALOG,
        COURSE_MAP,
        get_course_by_code,
        get_course_choices,
        evaluate_student_for_course,
        evaluate_all_courses,
    )


CATALOG_HEADERS = [
    "Kode",
    "Nama Mata Kuliah",
    "SKS",
    "Sem",
    "Jadwal",
    "Prasyarat MK",
    "Min Total SKS",
    "Min IPK",
    "Status Anda",
]


def format_course_detail_html(course: dict) -> str:
    """Membuat kartu informasi mata kuliah yang dipilih dengan bahasa yang jelas."""
    if not course:
        return ""

    if course["prasyarat_mk"]:
        prasyarat_list = [
            f"<b>{k}</b> ({COURSE_MAP[k]['nama']})" if k in COURSE_MAP else f"<b>{k}</b>"
            for k in course["prasyarat_mk"]
        ]
        prasyarat_html = ", ".join(prasyarat_list)
    else:
        prasyarat_html = "<i>Tidak ada (boleh diambil tanpa prasyarat MK)</i>"

    min_sks_text = (
        f"Minimal <b>{course['min_total_sks']} SKS</b> sudah lulus"
        if course["min_total_sks"] > 0
        else "Tidak ada minimal total SKS"
    )
    min_ipk_text = (
        f"Minimal <b>{course['min_ipk']:.2f}</b>"
        if course["min_ipk"] > 0
        else "Tidak ada batas minimal IPK"
    )

    return f"""
    <div style="background-color: #f8fafc; border: 1px solid #cbd5e1; border-radius: 10px; padding: 14px 16px; margin-bottom: 14px;">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 8px; margin-bottom: 8px;">
            <div style="font-size: 1.08rem; font-weight: 700; color: #0f172a;">
                📘 {course['kode']} — {course['nama']}
            </div>
            <span style="background-color: #dbeafe; color: #1e40af; font-weight: 700; padding: 4px 10px; border-radius: 999px; font-size: 0.85rem;">
                {course['sks']} SKS • Semester {course['semester']} ({course['kategori']})
            </span>
        </div>
        <p style="margin: 0 0 10px 0; color: #475569; font-size: 0.9rem;">{course['deskripsi']}</p>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); gap: 8px; font-size: 0.88rem; color: #334155;">
            <div>🕒 <b>Jadwal:</b> {course['jadwal']['label']}</div>
            <div>📚 <b>Syarat MK Lulus:</b> {prasyarat_html}</div>
            <div>🎓 <b>Syarat Total SKS:</b> {min_sks_text}</div>
            <div>📈 <b>Syarat IPK:</b> {min_ipk_text}</div>
        </div>
    </div>
    """


def auto_fill_previous_courses(semester_mahasiswa: int):
    """Mengisi otomatis MK semester sebelumnya dan estimasi total SKS lulus agar user tidak repot centang satu-satu."""
    sem = int(semester_mahasiswa or 1)
    lulus = [c["kode"] for c in COURSE_CATALOG if c["semester"] < sem]
    total_sks = sum(COURSE_MAP[k]["sks"] for k in lulus)
    # Estimasi SKS kumulatif realistis (termasuk MK umum/lain di tiap semester ~18-20 SKS/sem)
    estimasi_sks_kumulatif = max(total_sks, (sem - 1) * 18) if sem > 1 else 0
    return lulus, estimasi_sks_kumulatif


def update_course_preview(target_kode: str) -> str:
    """Memperbarui kartu info mata kuliah saat dropdown diganti."""
    course = get_course_by_code(target_kode)
    return format_course_detail_html(course)


def process_ui_recommendation(
    target_kode: str,
    semester_mahasiswa: int,
    ipk: float,
    total_sks_lulus: int,
    batas_sks_semester: int,
    sks_krs_berjalan: int,
    mk_lulus: list,
    mk_sedang_diambil: list,
):
    """
    Menghubungkan input profil nyata mahasiswa ke mesin inferensi SC11 dan
    menghasilkan output yang ramah bagi orang awam serta jejak AI yang lengkap.
    """
    if not target_kode:
        target_kode = "SI501"

    eval_res = evaluate_student_for_course(
        target_kode=target_kode,
        semester_mahasiswa=int(semester_mahasiswa or 1),
        ipk=float(ipk or 0.0),
        total_sks_lulus=int(total_sks_lulus or 0),
        batas_sks_semester=int(batas_sks_semester or 24),
        sks_krs_berjalan=int(sks_krs_berjalan or 0),
        mk_lulus=mk_lulus or [],
        mk_sedang_diambil=mk_sedang_diambil or [],
    )

    course = eval_res["course"]
    res = eval_res["recommendation"]
    fact_details = eval_res["fact_details"]
    saran_konkret = eval_res["saran_konkret"]
    sisa_sks = eval_res["sisa_sks"]

    course_info_html = format_course_detail_html(course)

    # 1. Banner Status Keputusan (Bahasa Sederhana & Jelas)
    status = res["status"]
    if status == "BOLEH MENGAMBIL":
        status_html = f"""
        <div style="background-color: #d1fae5; border-left: 6px solid #10b981; padding: 16px; border-radius: 10px; margin-bottom: 14px;">
            <h3 style="color: #065f46; margin: 0 0 6px 0; font-size: 1.25rem;">✅ BOLEH MENGAMBIL MATA KULIAH INI</h3>
            <p style="color: #047857; margin: 0; font-weight: 500;">
                Semua syarat untuk mengambil <b>{course['kode']} - {course['nama']} ({course['sks']} SKS)</b> sudah terpenuhi.
                Sisa jatah SKS Anda setelah mengambil mata kuliah ini masih <b>{sisa_sks - course['sks']} SKS</b>.
            </p>
        </div>
        """
    elif status == "PERLU KONSULTASI DPA":
        status_html = f"""
        <div style="background-color: #fef3c7; border-left: 6px solid #f59e0b; padding: 16px; border-radius: 10px; margin-bottom: 14px;">
            <h3 style="color: #92400e; margin: 0 0 6px 0; font-size: 1.25rem;">⚠️ PERLU KONSULTASI DOSEN PEMBIMBING (DPA)</h3>
            <p style="color: #b45309; margin: 0; font-weight: 500;">
                Prasyarat mata kuliah & total SKS lulus Anda sudah aman, tetapi masih ada kendala di IPK, jadwal, semester, atau jatah SKS.
                Silakan cek rincian di bawah dan konsultasikan dengan DPA Anda.
            </p>
        </div>
        """
    else:
        status_html = f"""
        <div style="background-color: #fee2e2; border-left: 6px solid #ef4444; padding: 16px; border-radius: 10px; margin-bottom: 14px;">
            <h3 style="color: #991b1b; margin: 0 0 6px 0; font-size: 1.25rem;">❌ BELUM MEMENUHI SYARAT</h3>
            <p style="color: #b91c1c; margin: 0; font-weight: 500;">
                Anda belum bisa mengambil <b>{course['kode']} - {course['nama']} ({course['sks']} SKS)</b> karena prasyarat mata kuliah atau syarat minimal total SKS lulus belum terpenuhi.
            </p>
        </div>
        """

    # 2. Penjelasan Mudah Dipahami (HTML Checklist + Saran)
    checklist_rows = []
    for fact_key in PRIMARY_FACTS:
        detail = fact_details[fact_key]
        if detail["terpenuhi"]:
            badge = "<span style='color: #065f46; background: #d1fae5; padding: 2px 8px; border-radius: 6px; font-weight: 700; font-size: 0.8rem;'>✅ TERPENUHI</span>"
            border_c = "#10b981"
        else:
            badge = "<span style='color: #991b1b; background: #fee2e2; padding: 2px 8px; border-radius: 6px; font-weight: 700; font-size: 0.8rem;'>❌ BELUM</span>"
            border_c = "#ef4444"

        checklist_rows.append(f"""
        <div style="border-left: 4px solid {border_c}; background: #ffffff; border-top: 1px solid #e2e8f0; border-right: 1px solid #e2e8f0; border-bottom: 1px solid #e2e8f0; border-radius: 6px; padding: 10px 12px; margin-bottom: 8px;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 4px;">
                <strong style="color: #1e293b; font-size: 0.95rem;">{detail['judul']}</strong>
                {badge}
            </div>
            <div style="color: #475569; font-size: 0.88rem; line-height: 1.4;">{detail['penjelasan']}</div>
        </div>
        """)

    saran_items = "".join(f"<li style='margin-bottom: 4px;'>{s}</li>" for s in saran_konkret)
    friendly_summary_html = f"""
    <div>
        <h4 style="margin: 4px 0 10px 0; color: #0f172a;">Rincian Pengecekan 5 Syarat Utama:</h4>
        {''.join(checklist_rows)}
        <div style="background-color: #eff6ff; border: 1px solid #bfdbfe; border-radius: 8px; padding: 12px 14px; margin-top: 12px;">
            <strong style="color: #1e3a8a; font-size: 0.95rem;">💡 Saran Langkah Selanjutnya:</strong>
            <ul style="margin: 6px 0 0 18px; padding: 0; color: #1e40af; font-size: 0.9rem;">
                {saran_items}
            </ul>
        </div>
    </div>
    """

    # 3. Tabel Seluruh Mata Kuliah & Status Kelayakan
    all_evals = evaluate_all_courses(
        semester_mahasiswa=int(semester_mahasiswa or 1),
        ipk=float(ipk or 0.0),
        total_sks_lulus=int(total_sks_lulus or 0),
        batas_sks_semester=int(batas_sks_semester or 24),
        sks_krs_berjalan=int(sks_krs_berjalan or 0),
        mk_lulus=mk_lulus or [],
        mk_sedang_diambil=mk_sedang_diambil or [],
    )
    catalog_rows = [
        [
            row["Kode"],
            row["Nama Mata Kuliah"],
            row["SKS"],
            row["Sem"],
            row["Jadwal"],
            row["Prasyarat MK"],
            row["Min Total SKS"],
            row["Min IPK"],
            row["Status"],
        ]
        for row in all_evals
    ]

    # 4. Format Rule Trace Forward Chaining
    forward_output = (
        "Penjelasan Singkat: Sistem mengubah data Anda menjadi fakta (misal: semester_sesuai, prasyarat_lulus, dll), "
        "lalu mencocokkan dengan aturan IF-THEN di bawah ini.\n\n"
        f"{res['rule_trace_text']}\n\n"
        f"KESIMPULAN AKHIR (INTERMEDIATE & GOAL FACTS):\n"
        f"{', '.join(res['conclusions']) if res['conclusions'] else 'Tidak ada kesimpulan baru.'}"
    )
    if res["r4_conflict_note"]:
        forward_output += f"\n\n{res['r4_conflict_note']}"

    # 5. Format Backward Chaining Proof
    backward_res = res["backward_boleh_ambil"]
    backward_text = (
        "Penjelasan Singkat: Sistem mencoba membuktikan target 'boleh_ambil' dari belakang ke depan "
        "dengan memeriksa apakah semua sub-syaratnya terbukti benar.\n\n"
        f"TARGET GOAL: 'boleh_ambil'\n"
        f"STATUS PEMBUKTIAN: {'TERBUKTI (TRUE)' if backward_res['terbukti'] else 'TIDAK TERBUKTI (FALSE)'}\n\n"
        "=== JEJAK PEMBUKTIAN POHON SUBGOAL (BACKWARD PROOF TREE) ===\n"
        + "\n".join(backward_res["proof"])
    )

    return (
        course_info_html,
        status_html,
        friendly_summary_html,
        catalog_rows,
        forward_output,
        backward_text,
    )


def create_ui():
    """
    Membuat antarmuka interaktif Gradio yang mudah dipahami orang awam,
    spesifik terhadap mata kuliah, bobot SKS, prasyarat MK, dan batas minimal total SKS.
    """
    try:
        import gradio as gr  # type: ignore
    except ImportError:
        print("\n" + "=" * 70)
        print("PEMBERITAHUAN SISTEM GRADIO:")
        print("Library 'gradio' belum terpasang di Python lokal Anda.")
        print("Untuk menjalankan antarmuka web di laptop, silakan jalankan:")
        print("    pip install gradio")
        print("Atau buka dan jalankan di Google Colab (library otomatis terpasang):")
        print("    AI_SC11_Rencana_Studi/06_NOTEBOOK/FINAL_SC11_Rencana_Studi.ipynb")
        print("=" * 70 + "\n")
        return None

    course_choices = get_course_choices()
    mk_checkbox_choices = [
        (f"{c['kode']} - {c['nama']} ({c['sks']} SKS | Sem {c['semester']})", c["kode"])
        for c in COURSE_CATALOG
    ]
    default_lulus = ["SI101", "SI102", "SI201", "SI202", "SI301", "SI302", "SI401", "SI402"]

    with gr.Blocks(title="SC11 - Sistem Rekomendasi Rencana Studi") as demo:
        gr.HTML("""
        <div style="background: linear-gradient(135deg, #1e3a8a 0%, #2563eb 100%); color: white; padding: 22px 24px; border-radius: 12px; margin-bottom: 18px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);">
            <h1 style="margin: 0; font-size: 1.7rem; font-weight: 700; color: #ffffff;">Sistem Rekomendasi Rencana Studi (KRS)</h1>
            <p style="margin: 6px 0 0 0; font-size: 0.98rem; color: #dbeafe;">
                Cek apakah Anda sudah memenuhi syarat mengambil suatu mata kuliah — lengkap dengan cek SKS, prasyarat, IPK, dan jadwal bentrok.
            </p>
            <p style="margin: 4px 0 0 0; font-size: 0.82rem; color: #93c5fd;">
                Universitas Dharma Wacana • S1 Sistem Informasi • Artificial Intelligence (Study Case 11)
            </p>
        </div>
        """)

        with gr.Row():
            # KOLOM KIRI: INPUT DATA MAHASISWA YANG KONKRET
            with gr.Column(scale=5):
                gr.Markdown("### 1. Pilih Mata Kuliah yang Ingin Diambil")
                target_course_dd = gr.Dropdown(
                    choices=course_choices,
                    value="SI501",
                    label="Mata Kuliah Tujuan",
                    info="Pilih mata kuliah untuk melihat SKS, jadwal, dan syarat kelulusannya"
                )

                gr.Markdown("### 2. Isi Data Akademik Anda Saat Ini")
                with gr.Row():
                    semester_input = gr.Slider(
                        minimum=1,
                        maximum=8,
                        step=1,
                        value=5,
                        label="Semester Anda Sekarang"
                    )
                    ipk_input = gr.Number(
                        value=3.25,
                        minimum=0.0,
                        maximum=4.0,
                        step=0.05,
                        label="IPK Saat Ini (0.00 - 4.00)"
                    )

                with gr.Row():
                    total_sks_lulus_input = gr.Number(
                        value=72,
                        minimum=0,
                        maximum=160,
                        step=1,
                        label="Total SKS yang Sudah Lulus",
                        info="Dipakai untuk cek syarat minimal total SKS (misal KP min 100 SKS)"
                    )
                    batas_sks_input = gr.Number(
                        value=24,
                        minimum=12,
                        maximum=24,
                        step=1,
                        label="Batas Maksimal SKS Semester Ini",
                        info="Jatah SKS maksimal KRS Anda (biasanya 20–24 SKS)"
                    )

                sks_krs_input = gr.Number(
                    value=15,
                    minimum=0,
                    maximum=24,
                    step=1,
                    label="Total SKS yang Sudah Dipilih di KRS Semester Ini",
                    info="Sistem akan menghitung sisa jatah SKS Anda secara otomatis"
                )

                with gr.Accordion("3. Mata Kuliah yang Sudah Lulus (Klik untuk ubah)", open=False):
                    btn_autofill_lulus = gr.Button(
                        "Otomatis Centang Semua MK Semester Sebelumnya",
                        size="sm",
                        variant="secondary"
                    )
                    mk_lulus_cb = gr.CheckboxGroup(
                        choices=mk_checkbox_choices,
                        value=default_lulus,
                        label="Centang mata kuliah yang sudah Anda luluskan"
                    )

                with gr.Accordion("4. Cek Bentrok Jadwal KRS (Opsional)", open=False):
                    mk_diambil_cb = gr.CheckboxGroup(
                        choices=mk_checkbox_choices,
                        value=["SI502"],
                        label="Mata kuliah lain yang sedang Anda ambil di KRS semester ini",
                        info="Dipakai untuk mengecek apakah jam kuliahnya bertabrakan"
                    )

                with gr.Row():
                    btn_recommend = gr.Button("🔍 Cek Kelayakan Sekarang", variant="primary", scale=2)
                    btn_reset = gr.Button("Reset", scale=1)

                gr.Markdown("---")
                gr.Markdown("#### Contoh Skenario Cepat (Klik untuk Coba):")
                with gr.Row():
                    preset_ok = gr.Button("1. Sem 5 Memenuhi Syarat", size="sm")
                    preset_prasyarat = gr.Button("2. Prasyarat & SKS Kurang", size="sm")
                    preset_bentrok = gr.Button("3. Jadwal Bentrok & SKS Penuh", size="sm")
                    preset_dpa = gr.Button("4. Perlu Konsultasi DPA", size="sm")
                    preset_maba = gr.Button("5. Mahasiswa Baru Sem 1", size="sm")

            # KOLOM KANAN: HASIL ANALISIS YANG JELAS
            with gr.Column(scale=7):
                gr.Markdown("### Hasil Pengecekan & Rekomendasi")
                course_detail_display = gr.HTML(label="Detail Mata Kuliah")
                status_display = gr.HTML(label="Status Keputusan")

                with gr.Tabs():
                    with gr.TabItem("📋 Penjelasan Mudah Dipahami"):
                        friendly_display = gr.HTML(label="Rincian Syarat & Saran")

                    with gr.TabItem("📚 Daftar Semua Mata Kuliah"):
                        gr.Markdown(
                            "Tabel ini menampilkan **semua mata kuliah yang tersedia**, bobot SKS masing-masing, "
                            "jadwal, prasyarat MK, minimal total SKS lulus, dan apakah Anda sudah boleh mengambilnya."
                        )
                        catalog_table = gr.Dataframe(
                            headers=CATALOG_HEADERS,
                            datatype=["str", "str", "number", "number", "str", "str", "str", "str", "str"],
                            interactive=False,
                            wrap=True
                        )

                    with gr.TabItem("🤖 Proses Berpikir AI (Forward Chaining)"):
                        forward_display = gr.Textbox(
                            label="Jejak Penalaran Maju (Forward Chaining Trace)",
                            lines=13,
                            interactive=False
                        )

                    with gr.TabItem("🔎 Pembuktian Syarat (Backward Chaining)"):
                        backward_display = gr.Textbox(
                            label="Pembuktian Mundur Goal 'boleh_ambil' (Backward Chaining)",
                            lines=13,
                            interactive=False
                        )

        all_inputs = [
            target_course_dd,
            semester_input,
            ipk_input,
            total_sks_lulus_input,
            batas_sks_input,
            sks_krs_input,
            mk_lulus_cb,
            mk_diambil_cb,
        ]
        all_outputs = [
            course_detail_display,
            status_display,
            friendly_display,
            catalog_table,
            forward_display,
            backward_display,
        ]

        # EVENT HANDLERS
        target_course_dd.change(
            fn=update_course_preview,
            inputs=[target_course_dd],
            outputs=[course_detail_display]
        )

        btn_autofill_lulus.click(
            fn=auto_fill_previous_courses,
            inputs=[semester_input],
            outputs=[mk_lulus_cb, total_sks_lulus_input]
        )

        btn_recommend.click(
            fn=process_ui_recommendation,
            inputs=all_inputs,
            outputs=all_outputs
        )

        btn_reset.click(
            fn=lambda: ("SI101", 1, 3.00, 0, 20, 0, [], []),
            inputs=[],
            outputs=all_inputs
        ).then(
            fn=process_ui_recommendation,
            inputs=all_inputs,
            outputs=all_outputs
        )

        # PRESETS
        preset_ok.click(
            fn=lambda: ("SI501", 5, 3.25, 72, 24, 15, default_lulus, ["SI502"]),
            inputs=[],
            outputs=all_inputs
        ).then(fn=process_ui_recommendation, inputs=all_inputs, outputs=all_outputs)

        preset_prasyarat.click(
            fn=lambda: ("SI701", 7, 3.10, 82, 24, 12, default_lulus, []),
            inputs=[],
            outputs=all_inputs
        ).then(fn=process_ui_recommendation, inputs=all_inputs, outputs=all_outputs)

        preset_bentrok.click(
            fn=lambda: ("SI503", 5, 3.30, 72, 24, 22, default_lulus, ["SI501"]),
            inputs=[],
            outputs=all_inputs
        ).then(fn=process_ui_recommendation, inputs=all_inputs, outputs=all_outputs)

        preset_dpa.click(
            fn=lambda: ("SI501", 5, 2.20, 68, 20, 18, default_lulus, ["SI502"]),
            inputs=[],
            outputs=all_inputs
        ).then(fn=process_ui_recommendation, inputs=all_inputs, outputs=all_outputs)

        preset_maba.click(
            fn=lambda: ("SI101", 1, 3.00, 0, 20, 12, [], ["SI102"]),
            inputs=[],
            outputs=all_inputs
        ).then(fn=process_ui_recommendation, inputs=all_inputs, outputs=all_outputs)

        # Load awal otomatis
        demo.load(
            fn=process_ui_recommendation,
            inputs=all_inputs,
            outputs=all_outputs
        )

    return demo


if __name__ == "__main__":
    demo = create_ui()
    if demo is not None:
        in_colab = ("google.colab" in sys.modules) or bool(os.environ.get("COLAB_RELEASE_TAG"))
        if in_colab:
            print("Terdeteksi Google Colab! Meluncurkan Gradio dengan share=True...")
            demo.launch(share=True, debug=False)
        else:
            print("Menjalankan antarmuka Gradio di http://127.0.0.1:7860...")
            demo.launch(server_name="127.0.0.1", server_port=7860, share=False)
    else:
        print("Aplikasi siap dijalankan di Google Colab atau setelah instalasi gradio.")
