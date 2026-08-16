from pyrogram import Client, filters
from pyrogram.types import Message

from config import OWNER_ID
from database.users import (
    ban_user,
    unban_user,
)


@Client.on_message(filters.private & filters.command("ban"))
async def ban_handler(client: Client, message: Message):

    if message.from_user.id != int(OWNER_ID):
        await message.reply_text(
            "❌ You are not authorized to use this command."
        )
        return

    if len(message.command) != 2:
        await message.reply_text(
            "Usage:\n/ban user_id"
        )
        return

    try:
        user_id = int(message.command[1])
    except ValueError:
        await message.reply_text(
            "❌ Invalid User ID."
        )
        return

    result = await ban_user(user_id)

    if result.matched_count == 0:
        await message.reply_text(
            "❌ User not found."
        )
        return

    await message.reply_text(
        f"✅ User `{user_id}` has been banned."
    )


@Client.on_message(filters.private & filters.command("unban"))
async def unban_handler(client: Client, message: Message):

    if message.from_user.id != int(OWNER_ID):
        await message.reply_text(
            "❌ You are not authorized to use this command."
        )
        return

    if len(message.command) != 2:
        await message.reply_text(
            "Usage:\n/unban user_id"
        )
        return

    try:
        user_id = int(message.command[1])
    except ValueError:
        await message.reply_text(
            "❌ Invalid User ID."
        )
        return

    result = await unban_user(user_id)

    if result.matched_count == 0:
        await message.reply_text(
            "❌ User not found."
        )
        return

    await message.reply_text(
        f"✅ User `{user_id}` has been unbanned."
    )