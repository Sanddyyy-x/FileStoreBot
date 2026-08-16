from config import OWNER_ID
from database.users import is_banned


async def check_ban(user_id: int):
    return await is_banned(user_id)


def is_owner(user_id: int):
    return user_id == int(OWNER_ID)