from datetime import datetime

from database.mongo import users


async def add_user(user):
    if await users.find_one({"_id": user.id}):
        return False

    await users.insert_one(
        {
            "_id": user.id,
            "first_name": user.first_name,
            "username": user.username,
            "joined_at": datetime.utcnow(),
            "is_banned": False,
        }
    )

    return True


async def total_users():
    return await users.count_documents({})

async def get_all_users():
    return users.find(
        {"is_banned": False},
        {"_id": 1}
    )
async def get_user(user_id: int):
    return await users.find_one(
        {"_id": user_id}
    )


async def is_banned(user_id: int):
    user = await get_user(user_id)

    if not user:
        return False

    return user.get("is_banned", False)
async def ban_user(user_id: int):
    return await users.update_one(
        {"_id": user_id},
        {
            "$set": {
                "is_banned": True
            }
        }
    )


async def unban_user(user_id: int):
    return await users.update_one(
        {"_id": user_id},
        {
            "$set": {
                "is_banned": False
            }
        }
    )