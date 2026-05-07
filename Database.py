from pymongo import MongoClient
from pymongo.errors import ConnectionFailure, ConfigurationError
import os
from dotenv import load_dotenv

load_dotenv()

def get_db():
    uri = os.getenv("MONGO_URI")
    if not uri:
        raise ValueError("MONGO_URI is not set in your .env file.")
    client = MongoClient(uri, serverSelectionTimeoutMS=5000)
    return client["portfolio_db"]

def get_projects():
    try:
        db = get_db()
        projects = list(
            db["projects"].find().sort([("pinned", -1), ("year", -1)])
        )
        return projects
    except (ConnectionFailure, ConfigurationError, ValueError) as e:
        print(f"Error: {e}")
        return _fallback_projects()

def _fallback_projects():
    return [
        {
            "title": "Luminary",
            "description": "A mood-based music recommendation engine.",
            "tags": ["Python", "FastAPI"],
            "link": "#",
            "pinned": True,
            "year": 2024,
        }
    ]