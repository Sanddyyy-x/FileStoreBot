from database.mongo import db

files = db["files"]


async def get_file_by_unique_id(file_unique_id: str):
    return await files.find_one(
        {"file_unique_id": file_unique_id}
    )


async def get_file_by_short_id(short_id: str):
    return await files.find_one(
        {"_id": short_id}
    )


async def add_file(
    short_id: str,
    file_unique_id: str,
    message_id: int,
):
    await files.insert_one(
        {
            "_id": short_id,
            "file_unique_id": file_unique_id,
            "message_id": message_id,
        }
    )


async def total_files():
    return await files.count_documents({})