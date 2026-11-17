import hashlib

'''
-hashlib.sha256()	Creates a SHA-256 hashing object
-"rb"	Reads the file in binary mode
-file.read(4096)	Reads 4 KB at a time
-sha256.update(data)	Adds each block to the hash
-hexdigest()	Returns the final hash as hexadecimal text'''

def calculate_file_hash(file_path: str) -> str:

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()