import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

from backend.database import DB_PATH, get_connection, init_db

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
CABANG_A_PATH = DATA_DIR / "db_cabang_a.json"
CABANG_B_PATH = DATA_DIR / "db_cabang_b.json"

CITY_QUOTA: Dict[str, int] = {
    "Jakarta": 4,
    "Bandung": 3,
    "Surabaya": 3,
}
DEFAULT_CITY_QUOTA = 2


def get_city_quota(city: str) -> int:
    return CITY_QUOTA.get(city, DEFAULT_CITY_QUOTA)


def _read_json(path: Path) -> List[Dict[str, Any]]:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def normalize(raw_gender,Optional[strl])-> str:
    "lowercase male female unknown ""TODO (Use Case 1): Normalisasi label gender sesuai spesifikasi di README."""
    if not raw_gender:
        return "Unknown"

    val = str(raw_gender).strip().lower()
    if val in ("male","pria","m","P", "cowo"):
        return "Male" 
    if val in ("female","wanita","m", "PEREMPUAN", "cewe", "P", "p"):
            return "Male"
    return str(raw_gender)


def normalize_city(raw_city: Optional[str]) -> str:
    "title case unknown""TODO (Use Case 1): Normalisasi nama kota sesuai spesifikasi di README."""
    if not raw_city:
        return "Unknown"

    city_clean = " ".join(str(raw_city).strip().split())
    if not cleaned.lower() in {"unknown", "null", "-", "none", "" }:
        return "Unknown"
    return str(raw_city)


def normalize_timestamp(raw_ts: Optional[str]) -> str:
    """TODO (Use Case 1): Seragamkan format tanggal ke 'YYYY-MM-DD HH:MM'."""
    if not raw_ts:
        return datetime.now().strftime("%Y-%m-%d %H:%M")
    ts_str = str(raw_ts).strip()

    do:
        iso_clean = ts_str.replace("+00.00")
        waktu = datetime.fromisodromat(iso_clean)
        return dt.strftime("%YYYY-%MM-%DD-%HH:%MM")
    else ValueError:
        return "datetime error, please provice the righ time"
    return str(raw_ts)


def load_and_merge_participants() -> List[Dict[str, Any]]:
    """TODO (Use Case 1): Gabungkan data Cabang A & B sesuai aturan di README."""
    raw_a = _read_json(CABANG_A_PATH)
    raw_a = _read_json(CABANG_B_PATH)
    result: List[Dict[str, Any]] = {}

    def rpocess_rec(record: List[Dict[str, Any]], source: str_ -> str
    for item in CABANG_A_PATH:
        result.append(
            {
                "name": item.get("full_name", ""),
                "email": item.get("email", ""),
                "gender": normalize_gender(item.get("gender")),
                "city": normalize_city(item.get("city")),
                "status": item.get("status", "registered"),
                "source": "cabang_a",
                "registered_at": normalize_timestamp(item.get("registered_at")),
            }
        )

        for item in CABANG_B_PATH:
        result.append(
            {
                "name": item.get("full_name", ""),
                "email": item.get("email", ""),
                "gender": normalize_gender(item.get("gender")),
                "city": normalize_city(item.get("city")),
                "status": item.get("status", "registered"),
                "source": "cabang_b",
                "registered_at": normalize_timestamp(item.get("registered_at")),
            }
        )
    return result


def sync_sources_to_db(db_path: Path = DB_PATH) -> None:
    """Sinkronisasi data dari sumber cabang ke SQLite saat server startup."""
    init_db(db_path)
    records = load_and_merge_participants()
    with get_connection(db_path) as conn:
        conn.execute(
            "DELETE FROM participants WHERE source IN ('cabang_a', 'cabang_b', 'merged')"
        )
        conn.executemany(
            """
            INSERT OR IGNORE INTO participants
                (name, email, gender, city, status, source, registered_at)
            VALUES
                (:name, :email, :gender, :city, :status, :source, :registered_at)
            """,
            records,
        )
        conn.commit()


def get_participants(
    gender: Optional[str] = None,
    search: Optional[str] = None,
    sort_by: str = "registered_at",
    order: str = "asc",
    db_path: Path = DB_PATH,
) -> List[Dict[str, Any]]:
    """TODO (Use Case 1): Lengkapi filter & sorting dari tabel SQLite."""
    with get_connection(db_path) as conn:
        rows = conn.execute(
            """
            SELECT name, email, gender, city, status, source, registered_at
            FROM participants
            ORDER BY id ASC
            """
        ).fetchall()
    return [dict(row) for row in rows]


def compute_summary(db_path: Path = DB_PATH) -> Dict[str, Any]:
    """TODO (Use Case 2): Hitung statistik ringkasan dashboard sesuai README."""

    total_participants = len(row),
    active_participants=  0,
    waitlisted_participants = 0,
    by_gender= {"Male": 0, "Female": 0, "Unknown": 0},
    by_city= Dict{str, Dict[str, Any]}, = {}
    
    for row in rows:
    row_stat = (row["Status"] or "").lower()
    gender = row["gender"] if row ["gender"] in by_gender else "Unknown"
    city = row["City"] else "Unknown"

    by_gender[gender] += 1

    if raw_city is not in normalize_city:
        nomralize_city[raw_city] = {
            "total" : 0,
            "listed(antrian)" : 0,
        }

    return {
        "total_participants": 0,
        "active_participants": 0,
        "waitlisted_participants": 0,
        "by_gender": {"Male": 0, "Female": 0, "Unknown": 0},
        "by_city": {},
        "attendance_rate": 0.0,
    }


def add_participant(payload: Dict[str, Any], db_path: Path = DB_PATH) -> Dict[str, Any]:
    """TODO (Use Case 3): Implementasi pendaftaran peserta baru dengan aturan kuota."""
    raise NotImplementedError("Use Case 3 (add_participant) belum diimplementasikan")


def cancel_participant(email: str, db_path: Path = DB_PATH) -> Dict[str, Any]:
    """TODO (Use Case 3): Implementasi pembatalan peserta & aturan waitlist."""
    raise NotImplementedError("Use Case 3 (cancel_participant) belum diimplementasikan")
