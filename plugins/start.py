from pyrogram import Client, filters
from pyrogram.types import (
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    CallbackQuery,
)

from config import (
    OWNER_USERNAME,
    UPDATES_CHANNEL,
    FORCE_SUB_CHANNEL,
    DATABASE_CHANNEL,
)

from database.users import add_user
from database.files import get_file_by_short_id
from helpers.force_sub import is_subscribed

START_TEXT = """
👋 **Welcome to FileStoreBot**

Store your Telegram files securely and generate permanent shareable links.

✨ **Features**

• 📁 Permanent File Storage
• 🔗 Permanent Shareable Links
• ♻️ Duplicate File Detection
• ⚡ Fast & Secure Delivery

📤 Simply send any supported file to get started.
"""

HELP_TEXT = """
📖 **How to Use**

1️⃣ Send any supported file.
2️⃣ The bot stores it securely.
3️⃣ You'll receive a permanent link.
4️⃣ Share the link with anyone.

📂 **Supported Files**

• Documents
• Photos
• Videos
• Audio
• Voice Messages
• Animations

📁 Use /mylinks anytime to view your stored links.
"""

ABOUT_TEXT = """
ℹ️ **About**

🤖 FileStoreBot

Built with:
• Python
• Pyrogram
• MongoDB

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

JOIN_BUTTONS = InlineKeyboardMarkup(
    [
        [
            InlineKeyboardButton(
                "📢 Join Channel",
                url=f"https://t.me/{UPDATES_CHANNEL}"
            )
        ],
        [
            InlineKeyboardButton(
                "🔄 Try Again",
                callback_data="check_sub"
            )
        ]
    ]
)


@Client.on_message(filters.command("start"))
async def start_handler(client: Client, message: Message):

    joined = True

    if FORCE_SUB_CHANNEL:
        joined = await is_subscribed(
            client,
            message.from_user.id,
            FORCE_SUB_CHANNEL
        )

    if not joined:
        await message.reply_text(
            "⚠️ **You must join our updates channel before using this bot.**",
            reply_markup=JOIN_BUTTONS
        )
        return

    await add_user(message.from_user)

    # /start <short_id>
    if len(message.command) > 1:
        short_id = message.command[1]
        print("Received short ID:", short_id)

        file = await get_file_by_short_id(short_id)
        print("Mongo result:", file)

        file = await get_file_by_short_id(short_id)

        if not file:
            await message.reply_text(
                "❌ **Invalid or expired file link.**"
            )
            return

        await client.copy_message(
            chat_id=message.chat.id,
            from_chat_id=DATABASE_CHANNEL,
            message_id=file["message_id"],
        )
        return

    await message.reply_text(
        START_TEXT,
        reply_markup=START_BUTTONS
    )


@Client.on_callback_query(filters.regex("^check_sub$"))
async def check_sub_callback(client: Client, query: CallbackQuery):

    joined = await is_subscribed(
        client,
        query.from_user.id,
        FORCE_SUB_CHANNEL
    )

    if not joined:
        await query.answer(
            "❌ Please join the channel first!",
            show_alert=True
        )
        return

    await add_user(query.from_user)

    await query.answer("✅ Verification successful!")

    await query.message.delete()

    await client.send_message(
        chat_id=query.message.chat.id,
        text=START_TEXT,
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