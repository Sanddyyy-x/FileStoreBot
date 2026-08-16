from pyrogram import Client, filters
from pyrogram.types import Message

from config import DATABASE_CHANNEL

from database.files import (
    get_file_by_unique_id,
    add_file,
)

from database.user_files import add_user_file
from helpers.id_generator import generate_file_id


def get_media(message: Message):
    return (
        message.document
        or message.video
        or message.audio
        or message.photo
        or message.animation
        or message.voice
    )


@Client.on_message(
    filters.private
    & (
        filters.document
        | filters.video
        | filters.audio
        | filters.photo
        | filters.animation
        | filters.voice
    )
)
async def store_file(client: Client, message: Message):

    media = get_media(message)

    file_unique_id = media.file_unique_id

    existing = await get_file_by_unique_id(file_unique_id)

    if existing:
        short_id = existing["_id"]

    else:
        short_id = await generate_file_id()

        copied = await message.copy(DATABASE_CHANNEL)

        await add_file(
            short_id=short_id,
            file_unique_id=file_unique_id,
            message_id=copied.id,
        )

    await add_user_file(message.from_user.id, short_id)
    bot = await client.get_me()

    link = f"https://t.me/{bot.username}?start={short_id}"

    if existing:
        text = (
            "♻️ **File already exists!**\n\n"
            f"🔗 `{link}`"
        )
    else:
        text = (
            "✅ **File stored successfully!**\n\n"
            f"🔗 `{link}`"
        )
    print("Generated short ID:", short_id)
    await message.reply_text(text)