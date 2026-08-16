from pyrogram import Client, filters
from pyrogram.types import Message


@Client.on_message(filters.command("id"))
async def id_command(client: Client, message: Message):

    if message.reply_to_message and message.reply_to_message.forward_from_chat:
        chat = message.reply_to_message.forward_from_chat

        return await message.reply_text(
            f"📢 <b>Channel Name:</b> {chat.title}\n"
            f"🆔 <b>Channel ID:</b> <code>{chat.id}</code>"
        )

    await message.reply_text(
        f"👤 Your ID: <code>{message.from_user.id}</code>\n"
        f"💬 Chat ID: <code>{message.chat.id}</code>"
    )