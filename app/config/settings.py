import os
from dotenv import load_dotenv

load_dotenv()

DB_HOST = os.getenv("DB_HOST", "postgres")
DB_NAME = os.getenv("DB_NAME", "guardtour_v4")
DB_USER = os.getenv("DB_USER", "guardadmin")
DB_PASSWORD = os.getenv("DB_PASSWORD", "Guard@123")

SECRET_KEY = os.getenv("SECRET_KEY", "GuardTour-V4-Secret")
