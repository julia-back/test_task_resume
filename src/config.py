import os
from dotenv import load_dotenv


load_dotenv()


def get_db_url():
    db_url = (f"postgresql://{os.getenv("DB_USER")}:{os.getenv("DB_PASSWORD")}"
              f"@{os.getenv("DB_HOST")}/{os.getenv("DB_NAME")}")
    return db_url


DATABASE_URL = get_db_url()
