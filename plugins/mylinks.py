from math import ceil

from pyrogram import Client, filters
from pyrogram.types import (
    Message,
    CallbackQuery,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
)

from database.user_files import (
    get_user_files,
    total_user_files,
)

FILES_PER_PAGE = 10


async def build_page(client: Client, user_id: int, page: int):
    total = await total_user_files(user_id)

    if total == 0:
        return (
            "📂 **Your Stored Files**\n\n"
            "You haven't stored any files yet.",
            None,
        )

    total_pages = max(1, ceil(total / FILES_PER_PAGE))

    page = max(1, min(page, total_pages))

    skip = (page - 1) * FILES_PER_PAGE

    cursor = await get_user_files(
        user_id=user_id,
        skip=skip,
        limit=FILES_PER_PAGE,
    )

    bot = await client.get_me()

    text = "📂 **Your Stored Files**\n\n"

    index = skip + 1

    async for item in cursor:
        text += (
            f"{index}. "
            f"https://t.me/{bot.username}?start={item['file_id']}\n"
        )
        index += 1

    text += (
        f"\n──────────────"
        f"\n📄 **Page:** {page}/{total_pages}"
        f"\n📊 **Total Files:** {total}"
    )

    buttons = []

    if total_pages > 1:
        row = []

        if page > 1:
            row.append(
                InlineKeyboardButton(
                    "⬅ Previous",
                    callback_data=f"mylinks:{page-1}",
                )
            )

        if page < total_pages:
            row.append(
                InlineKeyboardButton(
                    "Next ➡",
                    callback_data=f"mylinks:{page+1}",
                )
            )

        buttons.append(row)

    keyboard = (
        InlineKeyboardMarkup(buttons)
        if buttons
        else None
    )

    return text, keyboard


@Client.on_message(filters.private & filters.command("mylinks"))
async def mylinks_command(client: Client, message: Message):
    text, keyboard = await build_page(
        client,
        message.from_user.id,
        1,
    )

    await message.reply_text(
        text,
        reply_markup=keyboard,
        disable_web_page_preview=True,
    )


@Client.on_callback_query(filters.regex(r"^mylinks:\d+$"))
async def mylinks_callback(client: Client, query: CallbackQuery):
    page = int(query.data.split(":")[1])

    text, keyboard = await build_page(
        client,
        query.from_user.id,
        page,
    )

    await query.message.edit_text(
        text,
        reply_markup=keyboard,
        disable_web_page_preview=True,
    )

    await query.answer()