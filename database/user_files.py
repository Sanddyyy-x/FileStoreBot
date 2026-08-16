from datetime import datetime

from database.mongo import db

user_files = db["user_files"]


async def add_user_file(user_id: int, file_id: str):
    await user_files.update_one(
        {
            "user_id": user_id,
            "file_id": file_id
        },
        {
            "$setOnInsert": {
                "uploaded_at": datetime.utcnow()
            }
        },
        upsert=True
    )


async def get_user_files(user_id: int, skip: int = 0, limit: int = 10):
    return (
        user_files.find({"user_id": user_id})
        .sort("uploaded_at", -1)
        .skip(skip)
        .limit(limit)
    )


async def total_user_files(user_id: int):
    return await user_files.count_documents(
        {"user_id": user_id}
    )