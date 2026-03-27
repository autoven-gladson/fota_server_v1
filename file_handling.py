
CHUNK_SIZE = 1024

def read_file_chunk(_filename, _chunk, _size=CHUNK_SIZE):
    _offset = _chunk * CHUNK_SIZE
    data = None
    with open(_filename, 'rb') as f:
        f.seek(_offset)
        data = f.read(_size)
    
    if len(data) == 0:
        return None

    return data


if __name__ == "__main__":
    print(read_file_chunk('resources/firmwares/simple_ota.bin', 100))
