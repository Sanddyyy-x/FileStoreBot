from pyrogram.errors import UserNotParticipant


async def is_subscribed(client, user_id, channel_id):
    try:
        member = await client.get_chat_member(channel_id, user_id)
        print("Member status:", member.status)
        return True

    except Exception as e:
        print(type(e).__name__, e)
        return False