"""
Academic Study Plan Recommendation System (SC11)
Core AI Reasoning Engine: Forward Chaining, Backward Chaining, Knowledge Base,
Course Catalog, and Concrete Student Eligibility Evaluation.

Institusi: Universitas Dharma Wacana
Program Studi: S1 Sistem Informasi
Mata Kuliah: Artificial Intelligence
"""

from typing import List, Set, Dict, Tuple, Any, Optional

# 1. DEFINISI FAKTA UTAMA (PRIMARY FACTS)
PRIMARY_FACTS = [
    "semester_sesuai",
    "prasyarat_lulus",
    "sks_mencukupi",
    "tidak_bentrok",
    "ipk_memadai"
]

FACT_DESCRIPTIONS = {
    "semester_sesuai": "Mata kuliah ditawarkan pada semester yang sesuai dengan semester aktif mahasiswa",
    "prasyarat_lulus": "Mahasiswa telah menyelesaikan dan lulus seluruh mata kuliah prasyarat serta memenuhi minimal total SKS lulus",
    "sks_mencukupi": "Sisa jatah SKS semester mahasiswa mencukupi untuk bobot SKS mata kuliah ini",
    "tidak_bentrok": "Jadwal kuliah mata kuliah ini tidak berbenturan dengan mata kuliah lain yang sedang diambil",
    "ipk_memadai": "Indeks Prestasi Kumulatif (IPK) mahasiswa memenuhi standar kelayakan minimum"
}

FACT_FRIENDLY_LABELS = {
    "semester_sesuai": "Kesesuaian Semester",
    "prasyarat_lulus": "Prasyarat Mata Kuliah & Total SKS Lulus",
    "sks_mencukupi": "Kecukupan Jatah SKS Semester",
    "tidak_bentrok": "Jadwal Kuliah Tidak Bentrok",
    "ipk_memadai": "IPK Memenuhi Syarat Minimum"
}

# 2. DEFINISI BASELINE KNOWLEDGE BASE (PANDUAN SC11)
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
        "desc": "Mahasiswa direkomendasikan boleh mengambil mata kuliah jika syarat akademik, jadwal, dan SKS terpenuhi."
    },
    {
        "id": "R4",
        "if": ["prasyarat_lulus"],
        "then": "perlu_konsultasi",
        "desc": "Mahasiswa yang lulus prasyarat namun belum memenuhi seluruh syarat kelayakan otomatis perlu konsultasi ke Dosen Pembimbing Akademik (DPA)."
    }
]

# 3. KATALOG MATA KULIAH S1 SISTEM INFORMASI (LENGKAP DENGAN SKS, JADWAL, & PRASYARAT)
COURSE_CATALOG: List[Dict[str, Any]] = [
    {
        "kode": "SI101",
        "nama": "Algoritma & Pemrograman Dasar",
        "sks": 4,
        "semester": 1,
        "kategori": "Wajib",
        "jadwal": {"hari": "Senin", "mulai": "08:00", "selesai": "11:20", "label": "Senin, 08:00 - 11:20"},
        "prasyarat_mk": [],
        "min_total_sks": 0,
        "min_ipk": 0.00,
        "deskripsi": "Dasar logika pemrograman, variabel, percabangan, perulangan, dan fungsi."
    },
    {
        "kode": "SI102",
        "nama": "Pengantar Sistem Informasi",
        "sks": 3,
        "semester": 1,
        "kategori": "Wajib",
        "jadwal": {"hari": "Selasa", "mulai": "08:00", "selesai": "10:30", "label": "Selasa, 08:00 - 10:30"},
        "prasyarat_mk": [],
        "min_total_sks": 0,
        "min_ipk": 0.00,
        "deskripsi": "Konsep dasar sistem informasi, peran TI di organisasi, dan proses bisnis."
    },
    {
        "kode": "SI201",
        "nama": "Struktur Data",
        "sks": 3,
        "semester": 2,
        "kategori": "Wajib",
        "jadwal": {"hari": "Senin", "mulai": "13:00", "selesai": "15:30", "label": "Senin, 13:00 - 15:30"},
        "prasyarat_mk": ["SI101"],
        "min_total_sks": 12,
        "min_ipk": 2.00,
        "deskripsi": "Array, linked list, stack, queue, tree, graph, serta analisis kompleksitas."
    },
    {
        "kode": "SI202",
        "nama": "Matematika Diskrit",
        "sks": 3,
        "semester": 2,
        "kategori": "Wajib",
        "jadwal": {"hari": "Rabu", "mulai": "08:00", "selesai": "10:30", "label": "Rabu, 08:00 - 10:30"},
        "prasyarat_mk": [],
        "min_total_sks": 12,
        "min_ipk": 2.00,
        "deskripsi": "Logika proposisi, himpunan, relasi, fungsi, graf, dan kombinatorika."
    },
    {
        "kode": "SI301",
        "nama": "Basis Data",
        "sks": 4,
        "semester": 3,
        "kategori": "Wajib",
        "jadwal": {"hari": "Selasa", "mulai": "10:30", "selesai": "13:50", "label": "Selasa, 10:30 - 13:50"},
        "prasyarat_mk": ["SI101", "SI102"],
        "min_total_sks": 24,
        "min_ipk": 2.00,
        "deskripsi": "Perancangan ERD, normalisasi data, SQL, dan manajemen basis data relasional."
    },
    {
        "kode": "SI302",
        "nama": "Pemrograman Web",
        "sks": 3,
        "semester": 3,
        "kategori": "Wajib",
        "jadwal": {"hari": "Kamis", "mulai": "08:00", "selesai": "10:30", "label": "Kamis, 08:00 - 10:30"},
        "prasyarat_mk": ["SI101"],
        "min_total_sks": 24,
        "min_ipk": 2.00,
        "deskripsi": "Pengembangan aplikasi web menggunakan HTML, CSS, JavaScript, dan backend."
    },
    {
        "kode": "SI401",
        "nama": "Analisis & Perancangan Sistem",
        "sks": 3,
        "semester": 4,
        "kategori": "Wajib",
        "jadwal": {"hari": "Senin", "mulai": "09:00", "selesai": "11:30", "label": "Senin, 09:00 - 11:30"},
        "prasyarat_mk": ["SI102", "SI301"],
        "min_total_sks": 42,
        "min_ipk": 2.25,
        "deskripsi": "Pemodelan proses bisnis, UML, kebutuhan pengguna, dan arsitektur sistem."
    },
    {
        "kode": "SI402",
        "nama": "Statistika & Probabilitas",
        "sks": 3,
        "semester": 4,
        "kategori": "Wajib",
        "jadwal": {"hari": "Jumat", "mulai": "08:00", "selesai": "10:30", "label": "Jumat, 08:00 - 10:30"},
        "prasyarat_mk": ["SI202"],
        "min_total_sks": 40,
        "min_ipk": 2.00,
        "deskripsi": "Statistika deskriptif, distribusi probabilitas, dan uji hipotesis."
    },
    {
        "kode": "SI501",
        "nama": "Kecerdasan Buatan (Artificial Intelligence)",
        "sks": 3,
        "semester": 5,
        "kategori": "Wajib",
        "jadwal": {"hari": "Rabu", "mulai": "10:00", "selesai": "12:30", "label": "Rabu, 10:00 - 12:30"},
        "prasyarat_mk": ["SI201", "SI202"],
        "min_total_sks": 60,
        "min_ipk": 2.50,
        "deskripsi": "Representasi pengetahuan, inferensi logika, pencarian heuristik, dan sistem pakar."
    },
    {
        "kode": "SI502",
        "nama": "Rekayasa Perangkat Lunak",
        "sks": 3,
        "semester": 5,
        "kategori": "Wajib",
        "jadwal": {"hari": "Kamis", "mulai": "10:00", "selesai": "12:30", "label": "Kamis, 10:00 - 12:30"},
        "prasyarat_mk": ["SI302", "SI401"],
        "min_total_sks": 60,
        "min_ipk": 2.25,
        "deskripsi": "SDLC, Agile/Scrum, pengujian perangkat lunak, dan jaminan kualitas."
    },
    {
        "kode": "SI503",
        "nama": "Sistem Pendukung Keputusan",
        "sks": 3,
        "semester": 5,
        "kategori": "Pilihan",
        "jadwal": {"hari": "Rabu", "mulai": "11:00", "selesai": "13:30", "label": "Rabu, 11:00 - 13:30"},
        "prasyarat_mk": ["SI301", "SI402"],
        "min_total_sks": 60,
        "min_ipk": 2.50,
        "deskripsi": "Pemodelan keputusan multi-kriteria (AHP, TOPSIS, SAW) untuk manajemen."
    },
    {
        "kode": "SI601",
        "nama": "Manajemen Proyek TI",
        "sks": 3,
        "semester": 6,
        "kategori": "Wajib",
        "jadwal": {"hari": "Selasa", "mulai": "13:00", "selesai": "15:30", "label": "Selasa, 13:00 - 15:30"},
        "prasyarat_mk": ["SI401", "SI502"],
        "min_total_sks": 80,
        "min_ipk": 2.50,
        "deskripsi": "Perencanaan jadwal, anggaran, risiko, dan pengelolaan tim proyek TI."
    },
    {
        "kode": "SI701",
        "nama": "Kerja Praktik / Magang Industri",
        "sks": 4,
        "semester": 7,
        "kategori": "Wajib",
        "jadwal": {"hari": "Jumat", "mulai": "13:00", "selesai": "15:00", "label": "Jumat, 13:00 - 15:00 (Bimbingan)"},
        "prasyarat_mk": ["SI502", "SI601"],
        "min_total_sks": 100,
        "min_ipk": 2.50,
        "deskripsi": "Praktik kerja lapangan di instansi/perusahaan untuk menerapkan ilmu Sistem Informasi."
    },
    {
        "kode": "SI801",
        "nama": "Skripsi / Tugas Akhir",
        "sks": 6,
        "semester": 8,
        "kategori": "Tugas Akhir",
        "jadwal": {"hari": "Jumat", "mulai": "15:00", "selesai": "17:00", "label": "Jumat, 15:00 - 17:00 (Bimbingan)"},
        "prasyarat_mk": ["SI501", "SI601", "SI701"],
        "min_total_sks": 120,
        "min_ipk": 2.75,
        "deskripsi": "Penelitian mandiri dan penyusunan karya ilmiah akhir jenjang S1 Sistem Informasi."
    }
]

COURSE_MAP: Dict[str, Dict[str, Any]] = {c["kode"]: c for c in COURSE_CATALOG}


def get_course_by_code(kode: str) -> Optional[Dict[str, Any]]:
    """Mengembalikan detail mata kuliah berdasarkan kode MK."""
    return COURSE_MAP.get(kode)


def get_course_choices() -> List[Tuple[str, str]]:
    """Mengembalikan daftar pilihan (label_ramah, kode) untuk dropdown UI."""
    choices = []
    for c in COURSE_CATALOG:
        label = f"{c['kode']} - {c['nama']} ({c['sks']} SKS | Sem {c['semester']})"
        choices.append((label, c["kode"]))
    return choices


def _time_to_minutes(time_str: str) -> int:
    """Konversi string HH:MM ke total menit sejak 00:00."""
    parts = time_str.strip().split(":")
    return int(parts[0]) * 60 + int(parts[1])


def schedules_conflict(jadwal_a: Dict[str, str], jadwal_b: Dict[str, str]) -> bool:
    """Mengecek apakah dua jadwal kuliah berada di hari yang sama dengan jam tumpang tindih."""
    if not jadwal_a or not jadwal_b:
        return False
    if jadwal_a.get("hari") != jadwal_b.get("hari"):
        return False
    start_a = _time_to_minutes(jadwal_a["mulai"])
    end_a = _time_to_minutes(jadwal_a["selesai"])
    start_b = _time_to_minutes(jadwal_b["mulai"])
    end_b = _time_to_minutes(jadwal_b["selesai"])
    return start_a < end_b and start_b < end_a


# 4. FORWARD CHAINING INFERENCE ENGINE
def forward_chaining(initial_facts: List[str], rules: List[Dict[str, Any]] = None) -> Tuple[Set[str], List[Dict[str, Any]]]:
    """
    Menjalankan penalaran maju (Forward Chaining) berdasarkan fakta awal dan kumpulan rule.
    Returns:
        - final_facts: himpunan seluruh fakta (fakta awal + fakta turunan)
        - fired_rules: daftar rule yang berhasil aktif beserta jejak reasoning-nya
    """
    if rules is None:
        rules = BASELINE_RULES

    facts = set(initial_facts)
    fired_rules = []
    changed = True

    while changed:
        changed = False
        for idx, rule in enumerate(rules, 1):
            rule_id = rule.get("id", f"R{idx}")
            conditions = set(rule["if"])
            conclusion = rule["then"]

            # Jika semua kondisi terpenuhi dan kesimpulan belum ada dalam fakta
            if conditions.issubset(facts) and conclusion not in facts:
                facts.add(conclusion)
                fired_rules.append({
                    "rule_id": rule_id,
                    "conditions": rule["if"],
                    "conclusion": conclusion,
                    "desc": rule.get("desc", ""),
                    "step": len(fired_rules) + 1
                })
                changed = True

    return facts, fired_rules


# 5. BACKWARD CHAINING INFERENCE ENGINE
def backward_chaining(
    goal: str,
    initial_facts: Set[str],
    rules: List[Dict[str, Any]] = None,
    visited: Set[str] = None,
    depth: int = 0
) -> Tuple[bool, List[str]]:
    """
    Menjalankan penalaran mundur (Backward Chaining) untuk membuktikan apakah suatu goal tercapai.
    Returns:
        - proved (bool): True jika goal terbukti, False jika tidak
        - proof_tree (List[str]): Jejak pembuktian pohon subgoal secara hierarkis
    """
    if rules is None:
        rules = BASELINE_RULES
    if visited is None:
        visited = set()

    indent = "  " * depth

    # Kasus Dasar 1: Goal sudah ada dalam fakta awal
    if goal in initial_facts:
        return True, [f"{indent}[FAKTA DASAR TERBUKTI] '{goal}' telah ada dalam fakta awal mahasiswa."]

    # Deteksi siklus (loop prevention)
    if goal in visited:
        return False, [f"{indent}[LOOP TERDETEKSI] Goal '{goal}' sedang dievaluasi di rantai pemanggilan atas."]

    visited.add(goal)

    # Cari candidate rules yang menghasilkan goal ini
    candidate_rules = [(rule.get("id", f"R{i}"), rule) for i, rule in enumerate(rules, 1) if rule["then"] == goal]

    if not candidate_rules:
        return False, [f"{indent}[GAGAL] Tidak ditemukan rule yang menghasilkan kesimpulan '{goal}'."]

    proof_logs = []
    for rule_id, rule in candidate_rules:
        proof_logs.append(f"{indent}[EVALUASI {rule_id}] Mencoba membuktikan goal '{goal}' melalui {rule_id}: IF {' AND '.join(rule['if'])} THEN {goal}")
        all_subgoals_met = True
        sub_proofs = []

        for sub in rule["if"]:
            proof_logs.append(f"{indent}  -> Mengecek subgoal: '{sub}'...")
            sub_ok, sub_log = backward_chaining(sub, initial_facts, rules, visited.copy(), depth + 2)
            sub_proofs.extend(sub_log)
            if not sub_ok:
                proof_logs.append(f"{indent}  [SUBGOAL GAGAL] Subgoal '{sub}' TIDAK dapat dibuktikan.")
                all_subgoals_met = False
                break
            else:
                proof_logs.append(f"{indent}  [SUBGOAL BERHASIL] Subgoal '{sub}' TERBUKTI.")

        proof_logs.extend(sub_proofs)

        if all_subgoals_met:
            proof_logs.append(f"{indent}[SUKSES] Goal '{goal}' BERHASIL TERBUKTI melalui rule {rule_id}.")
            return True, proof_logs

    proof_logs.append(f"{indent}[KESIMPULAN GAGAL] Seluruh kandidat rule untuk goal '{goal}' tidak dapat dipenuhi.")
    return False, proof_logs


# 6. AUDIT LOGIKA RULE DAN REKOMENDASI KEPUTUSAN TERPADU
def generate_recommendation(selected_facts: List[str]) -> Dict[str, Any]:
    """
    Memproses fakta awal mahasiswa, menjalankan inference engine, dan menghasilkan
    analisis komprehensif lengkap dengan rule trace, penjelasan, dan audit logika R4.
    """
    facts_set = set(selected_facts)
    final_facts, fired = forward_chaining(selected_facts)
    conclusions = sorted(list(final_facts - set(PRIMARY_FACTS)))

    # Eksekusi Backward Chaining untuk goal utama 'boleh_ambil'
    goal_boleh_ambil, proof_boleh = backward_chaining("boleh_ambil", facts_set)
    goal_konsultasi, proof_konsultasi = backward_chaining("perlu_konsultasi", facts_set)

    # Analisis Status Rekomendasi
    status = "TIDAK MEMENUHI SYARAT"
    rekomendasi_utama = "Mahasiswa Belum Dapat Mengambil Mata Kuliah Ini"
    alasan_detail = []

    if "boleh_ambil" in final_facts:
        status = "BOLEH MENGAMBIL"
        rekomendasi_utama = "DIREKOMENDASIKAN: Mahasiswa Memenuhi Syarat Mengambil Mata Kuliah Ini"
        alasan_detail.append("Seluruh prasyarat akademik, kesesuaian jadwal, dan kuota SKS telah terverifikasi valid.")
    elif "perlu_konsultasi" in final_facts:
        status = "PERLU KONSULTASI DPA"
        rekomendasi_utama = "BERSYARAT: Mahasiswa Disarankan Melakukan Konsultasi dengan Dosen Pembimbing Akademik"
        alasan_detail.append("Mahasiswa telah memenuhi syarat prasyarat mata kuliah & total SKS lulus, namun beberapa syarat lain (IPK, Semester, Jadwal, atau Kuota SKS) belum terpenuhi.")
    else:
        status = "TIDAK MEMENUHI SYARAT"
        rekomendasi_utama = "DITOLAK: Mahasiswa Belum Memenuhi Prasyarat Dasar Maupun Komponen Kelayakan"
        alasan_detail.append("Prasyarat mata kuliah atau syarat minimal total SKS lulus belum terpenuhi.")

    # Analisis Komponen yang Kurang (Missing Facts)
    missing_facts = [f for f in PRIMARY_FACTS if f not in facts_set]

    # Catatan Khusus Audit R4
    r4_conflict_note = ""
    if "boleh_ambil" in final_facts and "perlu_konsultasi" in final_facts:
        r4_conflict_note = (
            "CATATAN AUDIT LOGIKA R4 (BASELINE CONFLICT):\n"
            "Rule R4 (IF prasyarat_lulus THEN perlu_konsultasi) ikut aktif bersamaan dengan R3 (boleh_ambil). "
            "Secara semantik akademik, mahasiswa yang sudah 'boleh_ambil' tidak diwajibkan konsultasi lagi. "
            "Namun sistem tetap mencatat firing R4 sesuai baseline dokumen SC11, dengan rekomendasi prioritas utama 'BOLEH MENGAMBIL'."
        )

    # Format Rule Trace Teks
    trace_lines = []
    trace_lines.append("=== RULE TRACE (PENELUSURAN RULE) ===")
    if not fired:
        trace_lines.append("Tidak ada rule yang aktif (Fakta input tidak memenuhi kondisi rule manapun).")
    else:
        for item in fired:
            trace_lines.append(f"Langkah {item['step']}: {item['rule_id']} aktif -> Kondisi [{', '.join(item['conditions'])}] terpenuhi -> Menghasilkan: '{item['conclusion']}'")
            trace_lines.append(f"          Keterangan: {item['desc']}")

    return {
        "status": status,
        "rekomendasi_utama": rekomendasi_utama,
        "input_facts": selected_facts,
        "missing_facts": missing_facts,
        "final_facts": sorted(list(final_facts)),
        "conclusions": conclusions,
        "fired_rules": fired,
        "rule_trace_text": "\n".join(trace_lines),
        "backward_boleh_ambil": {
            "terbukti": goal_boleh_ambil,
            "proof": proof_boleh
        },
        "backward_konsultasi": {
            "terbukti": goal_konsultasi,
            "proof": proof_konsultasi
        },
        "r4_conflict_note": r4_conflict_note,
        "alasan": " ".join(alasan_detail)
    }


# 7. EVALUASI KELAYAKAN SPESIFIK BERDASARKAN DATA NYATA MAHASISWA & KATALOG MK
def evaluate_student_for_course(
    target_kode: str,
    semester_mahasiswa: int,
    ipk: float,
    total_sks_lulus: int,
    batas_sks_semester: int,
    sks_krs_berjalan: int,
    mk_lulus: List[str],
    mk_sedang_diambil: Optional[List[str]] = None
) -> Dict[str, Any]:
    """
    Mengevaluasi profil nyata mahasiswa terhadap mata kuliah tujuan secara spesifik,
    mengubahnya menjadi 5 PRIMARY_FACTS, lalu menjalankan mesin AI Forward & Backward Chaining.
    """
    course = get_course_by_code(target_kode)
    if course is None:
        raise ValueError(f"Kode mata kuliah '{target_kode}' tidak ditemukan di katalog.")

    mk_lulus_set = set(mk_lulus or [])
    mk_ambil_list = [k for k in (mk_sedang_diambil or []) if k != target_kode]

    selected_facts: List[str] = []
    fact_details: Dict[str, Dict[str, Any]] = {}
    saran_konkret: List[str] = []

    # 1. Cek Kesesuaian Semester (boleh diambil jika semester mahasiswa >= semester MK dan paritas ganjil/genap sesuai, atau sesuai ketentuan umum)
    # Untuk mudah dipahami orang awam:
    # - Sesuai jika semester mahasiswa == semester MK, atau mahasiswa semester atas mengulang/mengambil MK di paritas yang sama (Ganjil/Genap)
    paritas_mhs = "Ganjil" if semester_mahasiswa % 2 == 1 else "Genap"
    paritas_mk = "Ganjil" if course["semester"] % 2 == 1 else "Genap"
    semester_ok = (semester_mahasiswa >= course["semester"]) and (paritas_mhs == paritas_mk or course["semester"] <= semester_mahasiswa)
    # Lebih spesifik: kalau semester mahasiswa < semester MK -> belum waktunya; kalau beda ganjil/genap (kecuali Skripsi/KP) -> tidak dibuka di semester ini
    if course["kategori"] == "Tugas Akhir" or course["kode"] == "SI701":
        semester_ok = semester_mahasiswa >= course["semester"]
        if semester_ok:
            sem_msg = f"Sesuai — Anda di Semester {semester_mahasiswa} (minimal Semester {course['semester']})."
        else:
            sem_msg = f"Belum Sesuai — Mata kuliah ini baru boleh diambil mulai Semester {course['semester']}, sedangkan Anda masih di Semester {semester_mahasiswa}."
            saran_konkret.append(f"Tunggu hingga Anda memasuki Semester {course['semester']} untuk mengambil {course['nama']}.")
    else:
        if semester_mahasiswa < course["semester"]:
            semester_ok = False
            sem_msg = f"Belum Sesuai — Mata kuliah ini untuk Semester {course['semester']} ({paritas_mk}), sedangkan Anda masih di Semester {semester_mahasiswa}."
            saran_konkret.append(f"Ambil mata kuliah yang ditawarkan untuk Semester {semester_mahasiswa} terlebih dahulu.")
        elif paritas_mhs != paritas_mk:
            semester_ok = False
            sem_msg = f"Tidak Dibuka — Saat ini Anda di Semester {semester_mahasiswa} ({paritas_mhs}), sedangkan {course['nama']} hanya dibuka pada Semester {paritas_mk} (Semester {course['semester']})."
            saran_konkret.append(f"Mata kuliah ini baru dibuka lagi pada semester {paritas_mk} berikutnya.")
        else:
            semester_ok = True
            sem_msg = f"Sesuai — Anda di Semester {semester_mahasiswa} ({paritas_mhs}) dan mata kuliah ini dibuka di Semester {paritas_mk} (Semester {course['semester']})."

    if semester_ok:
        selected_facts.append("semester_sesuai")
    fact_details["semester_sesuai"] = {
        "terpenuhi": semester_ok,
        "judul": FACT_FRIENDLY_LABELS["semester_sesuai"],
        "penjelasan": sem_msg
    }

    # 2. Cek Prasyarat Mata Kuliah & Minimal Total SKS Lulus
    required_mks = course["prasyarat_mk"]
    missing_mks = [mk for mk in required_mks if mk not in mk_lulus_set]
    min_total_sks = course["min_total_sks"]
    kurang_total_sks = max(0, min_total_sks - total_sks_lulus)

    already_passed = target_kode in mk_lulus_set
    prasyarat_ok = (len(missing_mks) == 0) and (kurang_total_sks == 0)

    prasyarat_parts = []
    if required_mks:
        if not missing_mks:
            nama_lulus = [f"{k} ({COURSE_MAP[k]['nama']})" for k in required_mks if k in COURSE_MAP]
            prasyarat_parts.append(f"Semua MK prasyarat sudah lulus: {', '.join(nama_lulus)}.")
        else:
            nama_kurang = [f"{k} ({COURSE_MAP[k]['nama']})" for k in missing_mks if k in COURSE_MAP]
            prasyarat_parts.append(f"Belum lulus MK prasyarat: {', '.join(nama_kurang)}.")
            saran_konkret.append(f"Selesaikan dan luluskan dulu mata kuliah prasyarat: {', '.join(nama_kurang)}.")
    else:
        prasyarat_parts.append("Tidak ada mata kuliah prasyarat khusus.")

    if min_total_sks > 0:
        if kurang_total_sks == 0:
            prasyarat_parts.append(f"Total SKS lulus Anda ({total_sks_lulus} SKS) sudah memenuhi syarat minimal ({min_total_sks} SKS).")
        else:
            prasyarat_parts.append(f"Total SKS lulus Anda baru {total_sks_lulus} SKS, padahal syarat minimal adalah {min_total_sks} SKS (kurang {kurang_total_sks} SKS lagi).")
            saran_konkret.append(f"Kumpulkan minimal {kurang_total_sks} SKS lulus tambahan agar mencapai batas {min_total_sks} SKS.")
    else:
        prasyarat_parts.append(f"Tidak ada syarat minimal total SKS lulus (Total SKS Anda: {total_sks_lulus} SKS).")

    if already_passed:
        prasyarat_parts.append("Catatan: Anda sudah menandai mata kuliah ini sebagai SUDAH LULUS (jika diambil lagi berarti mengulang untuk perbaikan nilai).")

    if prasyarat_ok:
        selected_facts.append("prasyarat_lulus")
    fact_details["prasyarat_lulus"] = {
        "terpenuhi": prasyarat_ok,
        "judul": FACT_FRIENDLY_LABELS["prasyarat_lulus"],
        "penjelasan": " ".join(prasyarat_parts)
    }

    # 3. Cek Kecukupan Jatah SKS Semester Ini
    sisa_sks = batas_sks_semester - sks_krs_berjalan
    sks_mk = course["sks"]
    sks_ok = sisa_sks >= sks_mk
    if sks_ok:
        sks_msg = (
            f"Mencukupi — Mata kuliah ini berbobot {sks_mk} SKS. "
            f"Sisa jatah SKS Anda masih {sisa_sks} SKS (batas {batas_sks_semester} SKS, sudah terpakai {sks_krs_berjalan} SKS)."
        )
    else:
        kekurangan_jatah = sks_mk - sisa_sks
        sks_msg = (
            f"Tidak Mencukupi — Mata kuliah ini butuh {sks_mk} SKS, sedangkan sisa jatah SKS Anda hanya {max(0, sisa_sks)} SKS "
            f"(batas {batas_sks_semester} SKS, sudah terpakai {sks_krs_berjalan} SKS; kurang {kekurangan_jatah} SKS)."
        )
        saran_konkret.append(f"Kurangi beban KRS semester ini minimal {kekurangan_jatah} SKS jika ingin memasukkan {course['nama']} ({sks_mk} SKS).")

    if sks_ok:
        selected_facts.append("sks_mencukupi")
    fact_details["sks_mencukupi"] = {
        "terpenuhi": sks_ok,
        "judul": FACT_FRIENDLY_LABELS["sks_mencukupi"],
        "penjelasan": sks_msg
    }

    # 4. Cek Bentrok Jadwal dengan MK yang Sedang Diambil di KRS
    conflicts = []
    for k_ambil in mk_ambil_list:
        other = get_course_by_code(k_ambil)
        if other and schedules_conflict(course["jadwal"], other["jadwal"]):
            conflicts.append(f"{other['kode']} - {other['nama']} ({other['jadwal']['label']})")

    tidak_bentrok = len(conflicts) == 0
    if tidak_bentrok:
        if mk_ambil_list:
            jadwal_msg = f"Aman — Jadwal {course['jadwal']['label']} tidak bentrok dengan {len(mk_ambil_list)} mata kuliah lain di KRS Anda."
        else:
            jadwal_msg = f"Aman — Jadwal kuliah adalah {course['jadwal']['label']} (tidak ada bentrok jadwal yang terdeteksi)."
    else:
        jadwal_msg = f"Bentrok — Jadwal {course['jadwal']['label']} bertabrakan dengan: {'; '.join(conflicts)}."
        saran_konkret.append(f"Pilih salah satu kelas atau atur ulang jadwal karena bentrok dengan {', '.join(conflicts)}.")

    if tidak_bentrok:
        selected_facts.append("tidak_bentrok")
    fact_details["tidak_bentrok"] = {
        "terpenuhi": tidak_bentrok,
        "judul": FACT_FRIENDLY_LABELS["tidak_bentrok"],
        "penjelasan": jadwal_msg
    }

    # 5. Cek Kelayakan IPK
    min_ipk = course["min_ipk"]
    ipk_ok = ipk >= min_ipk
    if ipk_ok:
        ipk_msg = f"Memenuhi Syarat — IPK Anda ({ipk:.2f}) memenuhi syarat minimal mata kuliah ini ({min_ipk:.2f})."
    else:
        ipk_msg = f"Belum Memenuhi — IPK Anda ({ipk:.2f}) masih di bawah batas minimal ({min_ipk:.2f})."
        saran_konkret.append(f"Tingkatkan IPK hingga minimal {min_ipk:.2f} atau konsultasikan dengan Dosen Pembimbing Akademik (DPA).")

    if ipk_ok:
        selected_facts.append("ipk_memadai")
    fact_details["ipk_memadai"] = {
        "terpenuhi": ipk_ok,
        "judul": FACT_FRIENDLY_LABELS["ipk_memadai"],
        "penjelasan": ipk_msg
    }

    # Jalankan Inference Engine SC11
    recommendation = generate_recommendation(selected_facts)

    if not saran_konkret and recommendation["status"] == "BOLEH MENGAMBIL":
        saran_konkret.append(f"Semua syarat terpenuhi! Anda dapat langsung memasukkan {course['kode']} - {course['nama']} ({course['sks']} SKS) ke dalam KRS.")

    return {
        "course": course,
        "selected_facts": selected_facts,
        "fact_details": fact_details,
        "recommendation": recommendation,
        "saran_konkret": saran_konkret,
        "sisa_sks": sisa_sks
    }


def evaluate_all_courses(
    semester_mahasiswa: int,
    ipk: float,
    total_sks_lulus: int,
    batas_sks_semester: int,
    sks_krs_berjalan: int,
    mk_lulus: List[str],
    mk_sedang_diambil: Optional[List[str]] = None
) -> List[Dict[str, Any]]:
    """
    Mengevaluasi seluruh mata kuliah dalam katalog agar mahasiswa dapat melihat
    mata kuliah apa saja yang tersedia, SKS-nya, prasyaratnya, dan status kelayakannya.
    """
    results = []
    mk_lulus_set = set(mk_lulus or [])
    for course in COURSE_CATALOG:
        eval_res = evaluate_student_for_course(
            target_kode=course["kode"],
            semester_mahasiswa=semester_mahasiswa,
            ipk=ipk,
            total_sks_lulus=total_sks_lulus,
            batas_sks_semester=batas_sks_semester,
            sks_krs_berjalan=sks_krs_berjalan,
            mk_lulus=mk_lulus,
            mk_sedang_diambil=mk_sedang_diambil
        )
        status = eval_res["recommendation"]["status"]
        if course["kode"] in mk_lulus_set:
            status_label = "Sudah Lulus"
        elif status == "BOLEH MENGAMBIL":
            status_label = "Boleh Diambil"
        elif status == "PERLU KONSULTASI DPA":
            status_label = "Konsultasi DPA"
        else:
            status_label = "Belum Memenuhi Syarat"

        prasyarat_str = ", ".join(course["prasyarat_mk"]) if course["prasyarat_mk"] else "-"
        results.append({
            "Kode": course["kode"],
            "Nama Mata Kuliah": course["nama"],
            "SKS": course["sks"],
            "Sem": course["semester"],
            "Jadwal": course["jadwal"]["label"],
            "Prasyarat MK": prasyarat_str,
            "Min Total SKS": f"{course['min_total_sks']} SKS",
            "Min IPK": f"{course['min_ipk']:.2f}",
            "Status": status_label
        })
    return results


if __name__ == "__main__":
    print("Testing academic_advisor module...")
    sample_facts = ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"]
    res = generate_recommendation(sample_facts)
    print(f"Status: {res['status']}")
    print(f"Kesimpulan: {res['conclusions']}")
    print(f"Rule Fired: {[r['rule_id'] for r in res['fired_rules']]}")

    print("\nTesting concrete evaluation for SI501 (Kecerdasan Buatan)...")
    eval_res = evaluate_student_for_course(
        target_kode="SI501",
        semester_mahasiswa=5,
        ipk=3.25,
        total_sks_lulus=68,
        batas_sks_semester=24,
        sks_krs_berjalan=15,
        mk_lulus=["SI101", "SI102", "SI201", "SI202", "SI301", "SI302", "SI401", "SI402"],
        mk_sedang_diambil=["SI502"]
    )
    print("Concrete Status:", eval_res["recommendation"]["status"])
    for k, v in eval_res["fact_details"].items():
        print(f" - {v['judul']}: {'OK' if v['terpenuhi'] else 'GAGAL'} -> {v['penjelasan']}")
