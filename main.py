from fastapi import FastAPI, Response
    
import database_handling as dbh
import file_handling as fh
    
    
dbh.init_db()

app = FastAPI()

@app.get("/")
def root():
    return {"message": "testing"}

@app.get("/fota")
def serve_firmware(avin: str, chunkId: int):
    _version = dbh.get_firmware_version_for_device_from_db(avin)
    _chunk = fh.read_file_chunk("recources/firmwares/" + _version + ".bin", 0)

    return Response(content=_chunk, media_type="application/octet-stream")
    # return {"chunk_id": chunkId, "chunk_data": chunk}
    

@app.get("/setFirmwareVersion")
def set_firmware_version(avin: str, firmwareVersion: str):
    dbh.set_firmware_version_for_device_in_db(avin, firmwareVersion)
    return {"status": "Done"}


@app.get("/getFirmwareVersion")
def get_firmware_version(avin: str):

    version = str(dbh.get_firmware_version_for_device_from_db(avin))
    
    return {"version": version}