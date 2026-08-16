import secrets
import string

from database.mongo import db

files = db["files"]

ALPHABET = string.ascii_letters + string.digits
ID_LENGTH = 10


async def generate_file_id():
    while True:
        file_id = "".join(
            secrets.choice(ALPHABET)
            for _ in range(ID_LENGTH)
        )

        exists = await files.find_one({"_id": file_id})

        if not exists:
            return file_id