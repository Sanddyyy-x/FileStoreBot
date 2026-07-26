from pyrogram import Client, filters
from pyrogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    CallbackQuery,
)

from config import OWNER_USERNAME, UPDATES_CHANNEL


START_TEXT = """
👋 **Welcome to FileStoreBot**

I can permanently store Telegram files and generate shareable links.

✨ **Features**
• Permanent File Storage
• Batch Links
• Fast & Secure

Choose an option below.
"""

HELP_TEXT = """
📖 **Help**

This is the first version of the bot.

Soon you'll be able to:
• Generate permanent links
• Create batch links
• Customize captions
• Manage settings
"""

ABOUT_TEXT = """
ℹ️ **About**

🤖 FileStoreBot

Built with:
• Python
• Pyrogram
• MongoDB (Coming Soon)

Version: 1.0
"""


buttons = [
    [
        InlineKeyboardButton("📖 Help", callback_data="help"),
        InlineKeyboardButton("ℹ️ About", callback_data="about"),
    ],
    [
        InlineKeyboardButton(
            "👨‍💻 Owner",
            url=f"https://t.me/{OWNER_USERNAME}"
        )
    ]
]

if UPDATES_CHANNEL:
    buttons.append(
        [
            InlineKeyboardButton(
                "📢 Updates",
                url=f"https://t.me/{UPDATES_CHANNEL}"
            )
        ]
    )

START_BUTTONS = InlineKeyboardMarkup(buttons)


@Client.on_message(filters.command("start"))
async def start_handler(client: Client, message: Message):
    await message.reply_text(
        START_TEXT,
        reply_markup=START_BUTTONS
    )


@Client.on_callback_query(filters.regex("^help$"))
async def help_callback(client: Client, query: CallbackQuery):
    await query.message.edit_text(
        HELP_TEXT,
        reply_markup=InlineKeyboardMarkup(
            [[InlineKeyboardButton("⬅️ Back", callback_data="home")]]
        )
    )


@Client.on_callback_query(filters.regex("^about$"))
async def about_callback(client: Client, query: CallbackQuery):
    await query.message.edit_text(
        ABOUT_TEXT,
        reply_markup=InlineKeyboardMarkup(
            [[InlineKeyboardButton("⬅️ Back", callback_data="home")]]
        )
    )


@Client.on_callback_query(filters.regex("^home$"))
async def home_callback(client: Client, query: CallbackQuery):
    await query.message.edit_text(
        START_TEXT,
        reply_markup=START_BUTTONS
    )