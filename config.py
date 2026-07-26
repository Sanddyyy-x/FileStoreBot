from os import getenv
from dotenv import load_dotenv

load_dotenv()

API_ID = int(getenv("API_ID"))
API_HASH = getenv("API_HASH")
BOT_TOKEN = getenv("BOT_TOKEN")

OWNER_USERNAME = getenv("OWNER_USERNAME")
UPDATES_CHANNEL = getenv("UPDATES_CHANNEL")

OWNER_ID = getenv("OWNER_ID")
MONGO_URI = getenv("MONGO_URI")
DATABASE_CHANNEL = getenv("DATABASE_CHANNEL")
FORCE_SUB_CHANNEL = getenv("FORCE_SUB_CHANNEL")