import aiosqlite
from config import DB_PATH

async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                first_name TEXT,
                district TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
        """)
        await db.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
        """)
        await db.commit()

async def save_user(user_id: int, username: str | None, first_name: str | None):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT INTO users(user_id, username, first_name) VALUES(?,?,?) "
            "ON CONFLICT(user_id) DO UPDATE SET username=excluded.username, first_name=excluded.first_name",
            (user_id, username, first_name)
        )
        await db.commit()

async def set_district(user_id: int, district: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("UPDATE users SET district=? WHERE user_id=?", (district, user_id))
        await db.commit()

async def get_notice():
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute("SELECT value FROM settings WHERE key='notice'")
        row = await cur.fetchone()
        return row[0] if row else "Пока нет объявлений."

async def set_notice(value: str):
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute(
            "INSERT INTO settings(key,value) VALUES('notice',?) "
            "ON CONFLICT(key) DO UPDATE SET value=excluded.value", (value,)
        )
        await db.commit()

async def get_stats():
    async with aiosqlite.connect(DB_PATH) as db:
        cur = await db.execute("SELECT COUNT(*) FROM users")
        users = (await cur.fetchone())[0]
        cur = await db.execute("SELECT district, COUNT(*) FROM users WHERE district IS NOT NULL GROUP BY district ORDER BY COUNT(*) DESC")
        districts = await cur.fetchall()
        return users, districts
