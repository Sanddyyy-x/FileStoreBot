from os import getenv
from dotenv import load_dotenv

load_dotenv()

API_ID = int(getenv("API_ID"))
API_HASH = getenv("API_HASH")
BOT_TOKEN = getenv("BOT_TOKEN")

OWNER_USERNAME = getenv("OWNER_USERNAME")
UPDATES_CHANNEL = getenv("UPDATES_CHANNEL")

OWNER_ID = int(getenv("OWNER_ID"))
MONGO_URI = getenv("MONGO_URI")
DATABASE_CHANNEL = int(getenv("DATABASE_CHANNEL"))
FORCE_SUB_CHANNEL = int(getenv("FORCE_SUB_CHANNEL", 0))

print("UPDATES_CHANNEL:", repr(UPDATES_CHANNEL))
print("FORCE_SUB_CHANNEL:", FORCE_SUB_CHANNEL)