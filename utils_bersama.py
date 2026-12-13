"""
utils_bersama.py - Modul utilitas dan evaluator bersama Kelompok 11.

Notasi:
- E : jumlah ujian (indeks 0 .. E-1)
- N : jumlah mahasiswa
- T : jumlah slot waktu (nomor slot 1 .. T)
- C : matriks konflik berukuran E x E
"""

import os
import glob
import json
import csv
import itertools
from collections import Counter
import numpy as np

# --- Konstanta Kesepakatan Kelompok ---
NAMA_FOLDER_KELOMPOK = "Kelompok 11 - Teknik Optimasi"
INSTANSI = {"hec-s-92": 18, "sta-f-83": 13, "yor-f-83": 21}

BOBOT_ARR = np.array([0, 16, 8, 4, 2, 1, 0])  # indeks = selisih slot; bentrok (0) dihitung terpisah
JARAK_MAKS = 5

BATAS_WAKTU_DETIK = 300
DAFTAR_SEED = list(range(10))  # GA: 0..9, MILP: 0
M_HUKUMAN = 1000               # penalti per mahasiswa bentrok untuk GA

KOLOM_HASIL = [
    "instans", "metode", "seed", "nilai_objektif_solver",
    "waktu_detik", "status", "gap", "file_jadwal"
]
STATUS_VALID = {"optimal", "layak_waktu_habis", "tidak_layak", "layak"}
METODE_VALID = ("MILP", "GA")

# Data uji skala kecil (4 ujian: A, B, C, D)
KODE_MINI = ["0001", "0002", "0003", "0004"]
MHS_MINI = [(0, 1), (1, 2), (0, 3), (2, 3)]
MHS_MINI_N5 = MHS_MINI + [(0,)]  # N=5, E=4
NILAI_OPTIMAL_MINI = {"contoh-mini": 4.0, "contoh-mini-n5": 3.2}


# --- Manajemen Path & Folder ---
def folder_kelompok():
    if os.environ.get("KELOMPOK_DIR"):
        return os.environ["KELOMPOK_DIR"]

    pola = [
        f"/content/drive/MyDrive/{NAMA_FOLDER_KELOMPOK}*",
        f"/content/drive/Shareddrives/*/{NAMA_FOLDER_KELOMPOK}*",
        f"/content/drive/.shortcut-targets-by-id/*/{NAMA_FOLDER_KELOMPOK}*"
    ]
    kandidat = [k for p in pola for k in sorted(glob.glob(p)) if os.path.isdir(k)]

    for k in kandidat:
        if os.path.isdir(os.path.join(k, "Dataset")):
            return k
    if kandidat:
        return kandidat[0]

    raise FileNotFoundError(f"Folder '{NAMA_FOLDER_KELOMPOK}' tidak ditemukan.")


def folder_hasil_preprocessing():
    return os.path.join(folder_kelompok(), "Hasil_Preprocessing")


def folder_eksperimen(metode, folder=None):
    dasar = folder if folder else os.path.join(folder_kelompok(), "Hasil_Eksperimen")
    path = os.path.join(dasar, metode)
    os.makedirs(path, exist_ok=True)
    return path


# --- Pemuatan & Pembuatan Paket Data ---
def muat_paket(nama, folder=None):
    folder = folder or folder_hasil_preprocessing()
    path_meta = os.path.join(folder, f"metadata_{nama}.json")
    path_npy = os.path.join(folder, f"matriks_konflik_{nama}.npy")

    for p in (path_meta, path_npy):
        if not os.path.isfile(p):
            raise FileNotFoundError(f"File tidak ditemukan: {p}. Jalankan preprocessing dahulu.")

    with open(path_meta, "r") as f:
        meta = json.load(f)

    C = np.load(path_npy)
    atas = np.argwhere(np.triu(C, 1) > 0)
    pi = atas[:, 0].astype(np.int64)
    pj = atas[:, 1].astype(np.int64)

    return {
        "nama": nama,
        "E": meta["E"],
        "N": meta["N"],
        "T": meta["T"],
        "kode_ujian": meta["kode_ujian"],
        "mhs_per_ujian_crs": np.array(meta["mhs_per_ujian_crs"], dtype=np.int64),
        "daftar_ujian_mhs": [tuple(u) for u in meta["daftar_ujian_mhs"]],
        "C": C,
        "pasangan_i": pi,
        "pasangan_j": pj,
        "pasangan_c": C[pi, pj],
        "statistik_konflik": meta["statistik_konflik"],
    }


def bangun_paket(nama, kode_ujian, daftar_ujian_mhs, T):
    E = len(kode_ujian)
    penghitung = Counter()
    per_ujian = np.zeros(E, dtype=np.int64)
    daftar = []

    for ujian in daftar_ujian_mhs:
        himpunan = tuple(sorted(set(ujian)))
        daftar.append(himpunan)
        for i in himpunan:
            per_ujian[i] += 1
        for i, j in itertools.combinations(himpunan, 2):
            penghitung[(i, j)] += 1

    pasangan = sorted(penghitung.items())
    pi = np.array([p[0][0] for p in pasangan], dtype=np.int64)
    pj = np.array([p[0][1] for p in pasangan], dtype=np.int64)
    pc = np.array([p[1] for p in pasangan], dtype=np.int64)

    C = np.zeros((E, E), dtype=np.int64)
    C[pi, pj] = pc
    C[pj, pi] = pc

    mungkin = E * (E - 1) // 2
    stat = {
        "jumlah_pasangan_konflik": int(len(pc)),
        "pasangan_mungkin": int(mungkin),
        "kepadatan_pasangan": float(len(pc) / mungkin) if mungkin else 0.0,
        "kepadatan_laman": float((C > 0).sum() / (E * E)),
        "total_konflik": int(pc.sum()),
        "konflik_terbesar": int(pc.max()) if len(pc) else 0,
        "rata_rata_konflik": float(pc.mean()) if len(pc) else 0.0,
    }

    return {
        "nama": nama,
        "E": E,
        "N": len(daftar),
        "T": int(T),
        "kode_ujian": list(kode_ujian),
        "mhs_per_ujian_crs": per_ujian,
        "daftar_ujian_mhs": daftar,
        "C": C,
        "pasangan_i": pi,
        "pasangan_j": pj,
        "pasangan_c": pc,
        "statistik_konflik": stat,
        "duplikat_dihapus": 0,
        "enrolmen_mentah": int(per_ujian.sum()),
        "enrolmen_bersih": int(per_ujian.sum()),
    }


def simpan_paket(paket, folder=None):
    folder = folder or folder_hasil_preprocessing()
    os.makedirs(folder, exist_ok=True)
    nama = paket["nama"]

    meta = {
        "nama": nama,
        "E": paket["E"],
        "N": paket["N"],
        "T": paket["T"],
        "duplikat_dihapus": paket.get("duplikat_dihapus", 0),
        "enrolmen_mentah": paket.get("enrolmen_mentah", 0),
        "enrolmen_bersih": paket.get("enrolmen_bersih", 0),
        "kode_ujian": paket["kode_ujian"],
        "mhs_per_ujian_crs": [int(x) for x in paket["mhs_per_ujian_crs"]],
        "statistik_konflik": paket["statistik_konflik"],
        "daftar_ujian_mhs": [list(map(int, u)) for u in paket["daftar_ujian_mhs"]],
    }

    with open(os.path.join(folder, f"metadata_{nama}.json"), "w") as f:
        json.dump(meta, f)
    np.save(os.path.join(folder, f"matriks_konflik_{nama}.npy"), paket["C"])


def siapkan_paket_mini(folder=None):
    simpan_paket(bangun_paket("contoh-mini", KODE_MINI, MHS_MINI, T=4), folder)
    simpan_paket(bangun_paket("contoh-mini-n5", KODE_MINI, MHS_MINI_N5, T=4), folder)


# --- Evaluator Jadwal ---
def periksa_kelayakan(jadwal, data):
    E, T = data["E"], data["T"]
    hasil = {
        "layak": False,
        "alasan": [],
        "slot": None,
        "pasangan_bentrok": 0,
        "mahasiswa_bentrok": 0
    }

    if len(jadwal) != E:
        hasil["alasan"].append(f"Panjang jadwal ({len(jadwal)}) tidak sesuai dengan E ({E})")
        return hasil

    slot = np.zeros(E, dtype=np.int64)
    tanpa_slot, di_luar, bukan_bulat = [], [], []

    for e, s in enumerate(jadwal):
        if s is None or (isinstance(s, float) and np.isnan(s)):
            tanpa_slot.append(e)
            continue
        if float(s) != int(s):
            bukan_bulat.append(e)
            continue
        slot[e] = int(s)
        if not (1 <= slot[e] <= T):
            di_luar.append(e)

    if tanpa_slot:
        hasil["alasan"].append(f"{len(tanpa_slot)} ujian belum mendapat slot (contoh indeks: {tanpa_slot[:5]})")
    if bukan_bulat:
        hasil["alasan"].append(f"{len(bukan_bulat)} ujian memiliki slot non-integer")
    if di_luar:
        hasil["alasan"].append(f"{len(di_luar)} ujian di luar rentang slot 1..{T} (contoh indeks: {di_luar[:5]})")
    if hasil["alasan"]:
        return hasil

    pi, pj, pc = data["pasangan_i"], data["pasangan_j"], data["pasangan_c"]
    bentrok = slot[pi] == slot[pj]

    hasil["slot"] = slot
    hasil["pasangan_bentrok"] = int(bentrok.sum())
    hasil["mahasiswa_bentrok"] = int(pc[bentrok].sum())

    if hasil["pasangan_bentrok"] > 0:
        contoh = [
            (data["kode_ujian"][pi[k]], data["kode_ujian"][pj[k]], int(pc[k]))
            for k in np.nonzero(bentrok)[0][:5]
        ]
        hasil["alasan"].append(
            f"{hasil['pasangan_bentrok']} pasangan ujian bentrok ({hasil['mahasiswa_bentrok']} mhs), contoh: {contoh}"
        )
        return hasil

    hasil["layak"] = True
    return hasil


def evaluasi_jadwal(jadwal, data):
    cek = periksa_kelayakan(jadwal, data)
    hasil = {
        "layak": cek["layak"],
        "alasan": cek["alasan"],
        "penalti_total": None,
        "nilai_objektif": None
    }
    if not cek["layak"]:
        return hasil

    slot = cek["slot"]
    selisih = np.abs(slot[data["pasangan_i"]] - slot[data["pasangan_j"]])
    bobot = BOBOT_ARR[np.minimum(selisih, JARAK_MAKS + 1)]
    total = int((data["pasangan_c"] * bobot).sum())

    hasil["penalti_total"] = total
    hasil["nilai_objektif"] = total / data["N"]
    return hasil


def fitness_ga(jadwal, data, M=M_HUKUMAN):
    slot = np.asarray(jadwal, dtype=np.int64)
    selisih = np.abs(slot[data["pasangan_i"]] - slot[data["pasangan_j"]])
    pc = data["pasangan_c"]

    penalti_jarak = (pc * BOBOT_ARR[np.minimum(selisih, JARAK_MAKS + 1)]).sum() / data["N"]
    mhs_bentrok = pc[selisih == 0].sum()
    return float(penalti_jarak + M * mhs_bentrok)


def periksa_nilai_solver(jadwal, nilai_solver, data, toleransi=1e-4):
    h = evaluasi_jadwal(jadwal, data)
    if not h["layak"]:
        return {
            "cocok": False, "layak": False,
            "nilai_evaluator": None, "selisih": None, "alasan": h["alasan"]
        }
    selisih = float(nilai_solver) - h["nilai_objektif"]
    return {
        "cocok": abs(selisih) <= toleransi,
        "layak": True,
        "nilai_evaluator": h["nilai_objektif"],
        "selisih": selisih,
        "alasan": []
    }


# --- Penyimpanan Hasil Eksperimen ---
def simpan_jadwal(instans, metode, seed, jadwal, folder=None):
    if metode not in METODE_VALID:
        raise ValueError(f"Metode harus salah satu dari {METODE_VALID}")

    nama_file = f"jadwal_{instans}_{metode}_s{int(seed)}.json"
    isi = {
        "instans": instans,
        "metode": metode,
        "seed": int(seed),
        "jadwal": [int(s) for s in jadwal]
    }

    path = os.path.join(folder_eksperimen(metode, folder), nama_file)
    with open(path, "w") as f:
        json.dump(isi, f)
    return nama_file


def muat_jadwal(instans, metode, seed, folder=None):
    nama_file = f"jadwal_{instans}_{metode}_s{int(seed)}.json"
    path = os.path.join(folder_eksperimen(metode, folder), nama_file)
    with open(path, "r") as f:
        return json.load(f)


def catat_hasil(metode, folder=None, **kolom):
    if metode not in METODE_VALID:
        raise ValueError(f"Metode harus salah satu dari {METODE_VALID}")

    tak_dikenal = set(kolom) - set(KOLOM_HASIL)
    if tak_dikenal:
        raise ValueError(f"Kolom tidak dikenal: {sorted(tak_dikenal)}")

    if "status" in kolom and kolom["status"] not in STATUS_VALID:
        raise ValueError(f"Status '{kolom['status']}' tidak valid")

    path = os.path.join(folder_eksperimen(metode, folder), f"hasil_{metode.lower()}.csv")
    file_baru = not os.path.isfile(path)

    with open(path, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=KOLOM_HASIL)
        if file_baru:
            writer.writeheader()
        baris = dict(kolom, metode=metode)
        writer.writerow({k: baris.get(k, "") for k in KOLOM_HASIL})

    return path
