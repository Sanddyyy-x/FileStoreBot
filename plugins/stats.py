from pyrogram import Client, filters
from pyrogram.types import Message

from config import OWNER_ID
from database.users import total_users
from database.files import total_files


@Client.on_message(filters.private & filters.command("stats"))
async def stats_command(client: Client, message: Message):

    if message.from_user.id != int(OWNER_ID):
        await message.reply_text(
            "❌ You are not authorized to use this command."
        )
        return

    users = await total_users()
    files = await total_files()

    text = (
        "📊 **Bot Statistics**\n\n"
        f"👥 **Total Users:** `{users}`\n"
        f"📂 **Total Files:** `{files}`"
    )

    await message.reply_text(text)