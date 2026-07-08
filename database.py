import sqlite3
import aiosqlite
from datetime import datetime
from typing import Optional, List
import logging

logger = logging.getLogger(__name__)

class Database:
    def __init__(self, db_path: str = "bot.db"):
        self.db_path = db_path
        self._init_db()
    
    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    user_id INTEGER PRIMARY KEY,
                    username TEXT,
                    first_name TEXT,
                    referral_count INTEGER DEFAULT 0,
                    referrer_id INTEGER,
                    reward_claimed INTEGER DEFAULT 0,
                    is_verified INTEGER DEFAULT 0,
                    is_banned INTEGER DEFAULT 0,
                    registered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS content (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    file_id TEXT NOT NULL,
                    content_type TEXT NOT NULL,
                    caption TEXT,
                    created_by INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS referrals (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    referrer_id INTEGER,
                    referred_id INTEGER,
                    is_valid INTEGER DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS banned_users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER UNIQUE,
                    banned_by INTEGER,
                    reason TEXT,
                    banned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            conn.commit()
    
    async def add_user(self, user_id: int, username: str = None, first_name: str = None, referrer_id: int = None) -> bool:
        try:
            async with aiosqlite.connect(self.db_path) as db:
                cursor = await db.execute("SELECT user_id FROM users WHERE user_id = ?", (user_id,))
                if await cursor.fetchone():
                    return False
                
                if referrer_id == user_id:
                    referrer_id = None
                
                await db.execute(
                    "INSERT INTO users (user_id, username, first_name, referrer_id) VALUES (?, ?, ?, ?)",
                    (user_id, username, first_name, referrer_id)
                )
                
                if referrer_id:
                    await db.execute(
                        "INSERT INTO referrals (referrer_id, referred_id) VALUES (?, ?)",
                        (referrer_id, user_id)
                    )
                    await db.execute(
                        "UPDATE users SET referral_count = referral_count + 1 WHERE user_id = ?",
                        (referrer_id,)
                    )
                
                await db.commit()
                return True
        except Exception as e:
            logger.error(f"Error adding user: {e}")
            return False
    
    async def get_user(self, user_id: int):
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
            return await cursor.fetchone()
    
    async def update_verification(self, user_id: int, status: bool = True):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "UPDATE users SET is_verified = ? WHERE user_id = ?",
                (1 if status else 0, user_id)
            )
            await db.commit()
    
    async def get_referral_count(self, user_id: int) -> int:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                "SELECT COUNT(*) FROM referrals WHERE referrer_id = ? AND is_valid = 1",
                (user_id,)
            )
            result = await cursor.fetchone()
            return result[0] if result else 0
    
    async def validate_referral(self, referrer_id: int, referred_id: int):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "UPDATE referrals SET is_valid = 1 WHERE referrer_id = ? AND referred_id = ?",
                (referrer_id, referred_id)
            )
            await db.commit()
    
    async def claim_reward(self, user_id: int):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "UPDATE users SET reward_claimed = 1 WHERE user_id = ?",
                (user_id,)
            )
            await db.commit()
    
    async def get_total_users(self) -> int:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("SELECT COUNT(*) FROM users")
            result = await cursor.fetchone()
            return result[0] if result else 0
    
    async def get_verified_users(self) -> int:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("SELECT COUNT(*) FROM users WHERE is_verified = 1")
            result = await cursor.fetchone()
            return result[0] if result else 0
    
    async def get_today_users(self) -> int:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                "SELECT COUNT(*) FROM users WHERE DATE(registered_at) = DATE('now')"
            )
            result = await cursor.fetchone()
            return result[0] if result else 0
    
    async def ban_user(self, user_id: int, banned_by: int, reason: str = None):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "UPDATE users SET is_banned = 1 WHERE user_id = ?",
                (user_id,)
            )
            await db.execute(
                "INSERT OR REPLACE INTO banned_users (user_id, banned_by, reason) VALUES (?, ?, ?)",
                (user_id, banned_by, reason)
            )
            await db.commit()
    
    async def unban_user(self, user_id: int):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "UPDATE users SET is_banned = 0 WHERE user_id = ?",
                (user_id,)
            )
            await db.execute(
                "DELETE FROM banned_users WHERE user_id = ?",
                (user_id,)
            )
            await db.commit()
    
    async def is_banned(self, user_id: int) -> bool:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute(
                "SELECT is_banned FROM users WHERE user_id = ?",
                (user_id,)
            )
            result = await cursor.fetchone()
            return bool(result and result[0])
    
    async def add_content(self, file_id: str, content_type: str, caption: str = None, created_by: int = None):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "INSERT INTO content (file_id, content_type, caption, created_by) VALUES (?, ?, ?, ?)",
                (file_id, content_type, caption, created_by)
            )
            await db.commit()
    
    async def get_all_content(self):
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("SELECT * FROM content ORDER BY created_at DESC")
            return await cursor.fetchall()
    
    async def delete_content(self, content_id: int):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("DELETE FROM content WHERE id = ?", (content_id,))
            await db.commit()
    
    async def get_all_users(self) -> List[int]:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("SELECT user_id FROM users WHERE is_banned = 0")
            users = await cursor.fetchall()
            return [u[0] for u in users]
    
    async def reset_reward(self, user_id: int):
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "UPDATE users SET reward_claimed = 0 WHERE user_id = ?",
                (user_id,)
            )
            await db.commit()
    
    async def get_referral_stats(self) -> dict:
        async with aiosqlite.connect(self.db_path) as db:
            cursor = await db.execute("SELECT COUNT(*) FROM referrals WHERE is_valid = 1")
            total = (await cursor.fetchone())[0]
            
            cursor = await db.execute("SELECT COUNT(*) FROM referrals")
            all_refs = (await cursor.fetchone())[0]
            
            return {
                "total_valid": total,
                "total_all": all_refs,
                "conversion": (total / all_refs * 100) if all_refs > 0 else 0
            }