"""
Academic Study Plan Recommendation System (SC11)
Core AI Reasoning Engine: Forward Chaining, Backward Chaining, Knowledge Base, and Rule Trace.

Institusi: Universitas Dharma Wacana
Program Studi: S1 Sistem Informasi
Mata Kuliah: Artificial Intelligence
"""

from typing import List, Set, Dict, Tuple, Any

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
    "prasyarat_lulus": "Mahasiswa telah menyelesaikan dan lulus seluruh mata kuliah prasyarat",
    "sks_mencukupi": "Sisa jatah SKS semester mahasiswa mencukupi untuk bobot mata kuliah ini",
    "tidak_bentrok": "Jadwal kuliah dan ujian mata kuliah tidak berbenturan dengan mata kuliah lain",
    "ipk_memadai": "Indeks Prestasi Kumulatif (IPK) mahasiswa memenuhi standar kelayakan minimum"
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

# 3. FORWARD CHAINING INFERENCE ENGINE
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


# 4. BACKWARD CHAINING INFERENCE ENGINE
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


# 5. AUDIT LOGIKA RULE DAN REKOMENDASI KEPUTUSAN TERPADU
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
        alasan_detail.append("Mahasiswa telah lulus prasyarat namun beberapa komponen penunjang (IPK, Jadwal, atau SKS) belum terpenuhi.")
    else:
        status = "TIDAK MEMENUHI SYARAT"
        rekomendasi_utama = "DITOLAK: Mahasiswa Belum Memenuhi Prasyarat Dasar Maupun Komponen Kelayakan"
        alasan_detail.append("Tidak ada rule rekomendasi yang dapat diaktifkan berdasarkan fakta yang dimasukkan.")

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


if __name__ == "__main__":
    print("Testing academic_advisor module...")
    sample_facts = ["semester_sesuai", "prasyarat_lulus", "sks_mencukupi", "tidak_bentrok", "ipk_memadai"]
    res = generate_recommendation(sample_facts)
    print(f"Status: {res['status']}")
    print(f"Kesimpulan: {res['conclusions']}")
    print(f"Rule Fired: {[r['rule_id'] for r in res['fired_rules']]}")
    print(res["rule_trace_text"])
    print("\nBackward Chaining 'boleh_ambil':", res["backward_boleh_ambil"]["terbukti"])

