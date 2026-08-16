from pyrogram import Client, filters
from pyrogram.types import Message

from config import OWNER_ID
from database.users import get_all_users


@Client.on_message(filters.private & filters.command("broadcast"))
async def broadcast_handler(client: Client, message: Message):

    if message.from_user.id != OWNER_ID:
        await message.reply_text(
            "❌ You are not authorized to use this command."
        )
        return

    if not message.reply_to_message:
        await message.reply_text(
            "Reply to a message with /broadcast"
        )
        return

    status = await message.reply_text(
        "📢 **Broadcast Started...**"
    )

    success = 0
    failed = 0

    users = await get_all_users()

    async for user in users:

        user_id = user["_id"]

        print(f"📨 Sending to: {user_id}")

        try:
            await message.reply_to_message.copy(chat_id=user_id)

            success += 1
            print(f"✅ Success: {user_id}")

        except Exception as e:

            failed += 1
            print(f"❌ Failed: {user_id}")
            print(f"Reason: {e}")

    await status.edit_text(
        "✅ **Broadcast Completed**\n\n"
        f"👥 Success : `{success}`\n"
        f"❌ Failed : `{failed}`"
    )