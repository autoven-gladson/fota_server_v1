import sqlite3

AVIN_STATUS_FILENAME = "avin_status.db"

def init_db():
    conn = sqlite3.connect(AVIN_STATUS_FILENAME)
    cur = conn.cursor()

    cur.execute("""
                CREATE TABLE IF NOT EXISTS avin_status (
                    avin TEXT PRIMARY KEY,
                    firmware_version TEXT,
                    allow_download INT,
                    allow_upgrade INT
                )
                """
                )
    
    conn.commit()
    conn.close()

init_db()

def set_firmware_version_for_device_in_db(avin: str, firmware_version: str, allow_download: int, allow_upgrade: int):
    conn = sqlite3.connect(AVIN_STATUS_FILENAME)
    cur = conn.cursor()
    
    cur.execute("""
                INSERT INTO avin_status(avin, firmware_version, allow_download, allow_upgrade)
                VALUES (?,?,?,?)
                ON CONFLICT(avin)
                DO UPDATE SET firmware_version=excluded.firmware_version
                """, (avin, firmware_version, allow_download, allow_upgrade))
    
    conn.commit()
    conn.close()

def get_firmware_version_for_device_from_db(avin: str):
    conn = sqlite3.connect(AVIN_STATUS_FILENAME)
    cur = conn.cursor()

    cur.execute("""
                SELECT firmware_version
                FROM avin_status
                WHERE avin=?
                """, (avin,)) 
    
    row = cur.fetchone()

    cur.close()

    if row:
        return row[0]
    else:
        return None


def set_upgrade_permission(avin: str, _permission: int):
    pass


def get_upgrade_permission(avin: str):
    conn = sqlite3.connect(AVIN_STATUS_FILENAME)
    cur = conn.cursor()

    cur.execute("""
                SELECT allow_upgrade
                FROM avin_status
                WHERE avin=?
                """, (avin,))

    row = cur.fetchone()
    cur.close()

    if row:
        return row[0]
    else:
        return None

if __name__ == "__main__":
    # create sample database
    init_db()
    set_firmware_version_for_device_in_db(avin="1234", firmware_version="simple_ota.bin", allow_download=1, allow_upgrade=1)
    
    print(get_firmware_version_for_device_from_db("1234"))
    print(type(get_upgrade_permission("1234")))
