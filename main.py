from fastapi import FastAPI, Response, HTTPException
    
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
    if not _version:
        raise HTTPException(
            status_code=404,
            detail=f"No version available for {avin}"
        )

    _chunk = fh.read_file_chunk("resources/firmwares/" + _version + ".bin", chunkId)
    
    if not _chunk:
        raise HTTPException(
            status_code=404,
            detail=f"chunk not available"
        )

    return Response(content=_chunk, media_type="application/octet-stream")
    

@app.get("/setFirmwareVersion")
def set_firmware_version(avin: str, firmwareVersion: str):
    dbh.set_firmware_version_for_device_in_db(avin, firmwareVersion)
    return {"status": "Done"}


@app.get("/getFirmwareVersion")
def get_firmware_version(avin: str):

    version = str(dbh.get_firmware_version_for_device_from_db(avin))
    return {"version": version}

@app.get("/deviceActions")
def permissions(avin: str, action: str):
    if action == "allowUpgrade":
        if 1 == dbh.get_upgrade_permission(avin):
            return {"status": "ok"}
        else:
            return {"status": "not_allowed"}

    raise HTTPException(404, detail=f'{action} is not a valid option')
    