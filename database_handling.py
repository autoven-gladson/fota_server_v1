import sqlite3

AVIN_STATUS_FILENAME = "avin_status.db"

def init_db():
    conn = sqlite3.connect(AVIN_STATUS_FILENAME)
    cur = conn.cursor()

    cur.execute("""
                CREATE TABLE IF NOT EXISTS avin_status (
                    avin TEXT PRIMARY KEY,
                    firmware_version TEXT
                )
                """
                )
    
    conn.commit()
    conn.close()

init_db()

def set_firmware_version_for_device_in_db(avin: str, firmware_version: str):
    conn = sqlite3.connect(AVIN_STATUS_FILENAME)
    cur = conn.cursor()
    
    cur.execute("""
                INSERT INTO avin_status(avin, firmware_version)
                VALUES (?,?)
                ON CONFLICT(avin)
                DO UPDATE SET firmware_version=excluded.firmware_version
                """, (avin, firmware_version))
    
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
    

if __name__ == "__main__":
    print(get_firmware_version_for_device_from_db("1234"))
