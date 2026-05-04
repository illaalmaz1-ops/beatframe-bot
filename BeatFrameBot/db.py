import aiosqlite

DB_NAME = "bot.db"

CHANNEL_ID = "@beatframechannel"


# ----------------- INIT DB -----------------
async def init_db():
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT,
            phone TEXT DEFAULT NULL,
            referrals INTEGER DEFAULT 0,
            generations INTEGER DEFAULT 3
        )
        """)
        await db.commit()


# ----------------- CHECK SUB -----------------
async def check_sub(bot, user_id: int):
    try:
        member = await bot.get_chat_member(CHANNEL_ID, user_id)
        return member.status in ["member", "administrator", "creator"]
    except Exception as e:
        print("SUB CHECK ERROR:", e)
        return False


# ----------------- USER -----------------
async def add_user(user_id, username):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("""
            INSERT OR IGNORE INTO users (user_id, username)
            VALUES (?, ?)
        """, (user_id, username))
        await db.commit()


async def get_user(user_id):
    async with aiosqlite.connect(DB_NAME) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute("""
            SELECT * FROM users WHERE user_id = ?
        """, (user_id,))
        return await cursor.fetchone()


# ----------------- PHONE -----------------
async def save_phone(user_id, phone):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("""
            UPDATE users
            SET phone = ?
            WHERE user_id = ?
        """, (phone, user_id))
        await db.commit()


# ----------------- STATS (FIXED - ДОБАВИЛ) -----------------
async def get_stats(user_id):
    async with aiosqlite.connect(DB_NAME) as db:
        cursor = await db.execute("""
            SELECT referrals, generations
            FROM users
            WHERE user_id = ?
        """, (user_id,))
        data = await cursor.fetchone()

        if data is None:
            return 0, 3

        return data[0], data[1]