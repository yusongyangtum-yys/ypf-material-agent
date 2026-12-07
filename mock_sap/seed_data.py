"""Create the mock SAP database and fill it with sample material data.

Run from the project root:
    python mock_sap/seed_data.py

This builds mock_sap/sap.db (SQLite) with three SAP standard tables:
    MARA - general material data (one row per material)
    MAKT - material descriptions (one row per material per language)
    MARD - stock per plant and storage location

The data deliberately contains realistic "dirty data" problems,
because cleaning and matching messy master data is what the Agent is for.
"""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "sap.db"

SCHEMA = """
DROP TABLE IF EXISTS MARD;
DROP TABLE IF EXISTS MAKT;
DROP TABLE IF EXISTS MARA;

-- MARA: general material data
CREATE TABLE MARA (
    MATNR TEXT PRIMARY KEY,   -- material number
    MTART TEXT NOT NULL,      -- material type (ERSA = spare parts)
    MATKL TEXT,               -- material group
    MEINS TEXT NOT NULL,      -- base unit of measure (EA = each)
    ERSDA TEXT                -- created on (date)
);

-- MAKT: material descriptions, one per language
CREATE TABLE MAKT (
    MATNR TEXT NOT NULL REFERENCES MARA(MATNR),
    SPRAS TEXT NOT NULL,      -- language key (E = English, S = Spanish)
    MAKTX TEXT,               -- short description (max 40 characters in SAP)
    PRIMARY KEY (MATNR, SPRAS)
);

-- MARD: stock per plant and storage location
CREATE TABLE MARD (
    MATNR TEXT NOT NULL REFERENCES MARA(MATNR),
    WERKS TEXT NOT NULL,      -- plant
    LGORT TEXT NOT NULL,      -- storage location
    LABST REAL NOT NULL,      -- unrestricted-use stock
    PRIMARY KEY (MATNR, WERKS, LGORT)
);
"""

# (MATNR, MTART, MATKL, MEINS, ERSDA)
MARA_ROWS = [
    ("100001", "ERSA", "VALVES",   "EA", "2019-03-12"),
    ("100002", "ERSA", "VALVES",   "EA", "2019-03-12"),
    ("100003", "ERSA", "FITTINGS", "EA", "2019-04-02"),
    ("100004", "ERSA", "FITTINGS", "EA", "2019-04-02"),
    ("100005", "ERSA", "VALVES",   "EA", "2020-07-21"),
    ("100006", "ERSA", "FITTINGS", "EA", "2020-07-21"),
    ("100007", "ERSA", "GASKETS",  "EA", "2021-01-15"),
    ("100008", "ERSA", "FITTINGS", "EA", "2021-05-30"),
    # Dirty data: duplicates of existing materials created later under new numbers
    ("100101", "ERSA", "VALVES",   "EA", "2023-09-08"),  # duplicate of 100001
    ("100102", "ERSA", "FITTINGS", "EA", "2024-02-19"),  # duplicate of 100003
    # Dirty data: wrong material group and unit
    ("100103", "ERSA", "MISC",     "PC", "2024-06-11"),  # really a valve; PC instead of EA
    # Dirty data: missing material group
    ("100104", "ERSA", None,       "EA", "2024-11-03"),
]

# (MATNR, SPRAS, MAKTX)
MAKT_ROWS = [
    ("100001", "E", "GATE VALVE 2IN CL150 CS FLANGED"),
    ("100001", "S", "VALVULA ESCLUSA 2PULG CL150 AC BRIDADA"),
    ("100002", "E", "BALL VALVE 1IN CL300 SS THREADED"),
    ("100002", "S", "VALVULA ESFERICA 1PULG CL300 AI ROSCADA"),
    ("100003", "E", "ELBOW 90DEG 2IN SCH40 CS BW"),
    ("100003", "S", "CODO 90 2PULG SCH40 AC SOLDAR"),
    ("100004", "E", "TEE EQUAL 2IN SCH40 CS BW"),
    ("100004", "S", "TE IGUAL 2PULG SCH40 AC SOLDAR"),
    ("100005", "E", "CHECK VALVE 3IN CL150 CS FLANGED"),
    ("100005", "S", "VALVULA RETENCION 3PULG CL150 AC BRIDADA"),
    ("100006", "E", "REDUCER CONC 3X2IN SCH40 CS BW"),
    ("100006", "S", "REDUCCION CONC 3X2PULG SCH40 AC SOLDAR"),
    ("100007", "E", "GASKET SPIRAL WOUND 2IN CL150 SS/GRAPH"),
    ("100008", "E", "FLANGE WN 2IN CL150 RF CS"),
    ("100008", "S", "BRIDA WN 2PULG CL150 RF AC"),
    # Dirty data: same item as 100001, written differently
    ("100101", "E", "VALVE GATE 2\" 150# C.S. FLG"),
    # Dirty data: same item as 100003, Spanish only, abbreviated
    ("100102", "S", "CODO 90° 2\" S40 AC"),
    # Dirty data: vague description
    ("100103", "E", "VALVE"),
    # Dirty data: no description at all for 100104 (no MAKT row)
]

# (MATNR, WERKS, LGORT, LABST)
# Plant AR01 = Buenos Aires logistics hub; 0001 = main store, 0099 = returns area
MARD_ROWS = [
    ("100001", "AR01", "0001", 24),
    ("100001", "AR01", "0099", 3),
    ("100002", "AR01", "0001", 40),
    ("100003", "AR01", "0001", 150),
    ("100003", "AR01", "0099", 12),
    ("100004", "AR01", "0001", 80),
    ("100005", "AR01", "0001", 6),
    ("100006", "AR01", "0001", 35),
    ("100007", "AR01", "0001", 300),
    ("100008", "AR01", "0001", 60),
    ("100101", "AR01", "0001", 5),
    ("100102", "AR01", "0099", 7),
    ("100103", "AR01", "0099", 2),
    # Dirty data: negative stock, a classic sign of postings out of sync
    ("100104", "AR01", "0001", -4),
]


def main():
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA)
    conn.executemany("INSERT INTO MARA VALUES (?, ?, ?, ?, ?)", MARA_ROWS)
    conn.executemany("INSERT INTO MAKT VALUES (?, ?, ?)", MAKT_ROWS)
    conn.executemany("INSERT INTO MARD VALUES (?, ?, ?, ?)", MARD_ROWS)
    conn.commit()
    conn.close()
    print(f"Created {DB_PATH}")
    print(f"  MARA: {len(MARA_ROWS)} materials")
    print(f"  MAKT: {len(MAKT_ROWS)} descriptions")
    print(f"  MARD: {len(MARD_ROWS)} stock records")


if __name__ == "__main__":
    main()
