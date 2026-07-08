#!/usr/bin/env python3
"""
PREMIUM 18+ CONTENT SHARE BOT
With Real Telegram Premium Custom Emojis & Colored Buttons
"""

import asyncio
import logging
import sys
from datetime import datetime
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.filters import Command, CommandStart
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from aiogram.utils.keyboard import InlineKeyboardBuilder

from config import config
from database import Database

# ============================================
# LOGGING SETUP
# ============================================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[logging.FileHandler('bot.log'), logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

# ============================================
# INITIALIZE
# ============================================
db = Database(config.DATABASE_PATH)
dp = Dispatcher(storage=MemoryStorage())

# ============================================
# TELEGRAM PREMIUM CUSTOM EMOJI IDs
# These will show as animated premium emojis for Telegram Premium users
# Non-premium users will see fallback text emojis
# ============================================
class PremiumEmoji:
    """Premium custom emoji IDs - Replace with your own via @Stickers bot"""
    
    # Animated premium emojis (these IDs are examples - create your own!)
    SPARKLES = '<tg-emoji emoji-id="5312156114822876977">✨</tg-emoji>'
    CROWN = '<tg-emoji emoji-id="5312168527505274354">👑</tg-emoji>'
    GEM = '<tg-emoji emoji-id="5312203488616409196">💎</tg-emoji>'
    FIRE = '<tg-emoji emoji-id="5312195972438760233">🔥</tg-emoji>'
    STAR = '<tg-emoji emoji-id="5312220501860357265">⭐</tg-emoji>'
    ROCKET = '<tg-emoji emoji-id="5312246939647823164">🚀</tg-emoji>'
    LOCK = '<tg-emoji emoji-id="5312239664397361582">🔒</tg-emoji>'
    UNLOCK = '<tg-emoji emoji-id="5314154887530949944">🔓</tg-emoji>'
    PARTY = '<tg-emoji emoji-id="5314107648753474683">🎉</tg-emoji>'
    TROPHY = '<tg-emoji emoji-id="5314169750694790710">🏆</tg-emoji>'
    GIFT = '<tg-emoji emoji-id="5314104111171708285">🎁</tg-emoji>'
    HEART = '<tg-emoji emoji-id="5312208200228084395">❤️</tg-emoji>'
    COOL = '<tg-emoji emoji-id="5314143905712323182">😎</tg-emoji>'
    MONEY = '<tg-emoji emoji-id="5314132138128191931">💰</tg-emoji>'
    VERIFIED = '<tg-emoji emoji-id="5314173265195907703">✅</tg-emoji>'
    CHANNEL = '<tg-emoji emoji-id="5314599957756644602">📢</tg-emoji>'
    VIDEO = '<tg-emoji emoji-id="5314535839867742053">🎥</tg-emoji>'
    PHOTO = '<tg-emoji emoji-id="5314529269444927801">🖼️</tg-emoji>'
    PROFILE = '<tg-emoji emoji-id="5314515599073540788">👤</tg-emoji>'
    INFO = '<tg-emoji emoji-id="5314521129938852746">ℹ️</tg-emoji>'
    HOME = '<tg-emoji emoji-id="5314518599766129329">🏠</tg-emoji>'
    PREMIUM_STAR = '<tg-emoji emoji-id="5312195972438760233">⭐</tg-emoji>'
    LIGHTNING = '<tg-emoji emoji-id="5312180984088632102">⚡</tg-emoji>'

# Shorthand for cleaner code
E = PremiumEmoji

# ============================================
# PREMIUM KEYBOARDS WITH COLORED BUTTONS
# ============================================
class Keyboards:
    """Premium keyboards with colored button indicators"""
    
    @staticmethod
    def start_menu():
        builder = InlineKeyboardBuilder()
        builder.row(
            InlineKeyboardButton(text=f"🟢 🔞 ᴜɴʟᴏᴄᴋ ᴄᴏɴᴛᴇɴᴛ", callback_data="unlock"),
            InlineKeyboardButton(text=f"🔴 📢 ᴊᴏɪɴ ᴄʜᴀɴɴᴇʟs", callback_data="channels")
        )
        builder.row(
            InlineKeyboardButton(text=f"🟡 ⭐ ᴘʀᴇᴍɪᴜᴍ", callback_data="premium"),
            InlineKeyboardButton(text=f"🔵 ℹ️ ʜᴇʟᴘ", callback_data="help")
        )
        builder.row(
            InlineKeyboardButton(text=f"🟣 👤 ᴘʀᴏғɪʟᴇ", callback_data="profile")
        )
        return builder.as_markup()
    
    @staticmethod
    def channels_menu(channels):
        builder = InlineKeyboardBuilder()
        builder.row(InlineKeyboardButton(
            text="✨ ᴊᴏɪɴ ᴀʟʟ ᴄʜᴀɴɴᴇʟs ᴛᴏ ᴜɴʟᴏᴄᴋ ✨",
            callback_data="header"
        ))
        
        colors = ["🔴", "🟠", "🟡", "🟢", "🔵"]
        for i, ch in enumerate(channels):
            url = f"https://t.me/{ch['username'].replace('@', '')}" if ch.get('username') else ch.get('invite_link', 'https://t.me/')
            builder.row(InlineKeyboardButton(
                text=f"{colors[i]} ᴄʜᴀɴɴᴇʟ {i+1}",
                url=url
            ))
        
        builder.row(InlineKeyboardButton(text="🟢 ✅ ᴠᴇʀɪғʏ ᴊᴏɪɴ", callback_data="verify"))
        builder.row(InlineKeyboardButton(text="⚪ 🏠 ʙᴀᴄᴋ", callback_data="home"))
        return builder.as_markup()
    
    @staticmethod
    def verified_menu():
        builder = InlineKeyboardBuilder()
        builder.row(
            InlineKeyboardButton(text="🟢 🎥 ᴠɪᴅᴇᴏs", callback_data="view_videos"),
            InlineKeyboardButton(text="🟢 🖼 ᴘʜᴏᴛᴏs", callback_data="view_photos")
        )
        builder.row(InlineKeyboardButton(text="🟡 💎 ᴘʀᴇᴍɪᴜᴍ", callback_data="premium"))
        builder.row(InlineKeyboardButton(text="⚪ 🏠 ʜᴏᴍᴇ", callback_data="home"))
        return builder.as_markup()
    
    @staticmethod
    def content_menu():
        builder = InlineKeyboardBuilder()
        builder.row(
            InlineKeyboardButton(text="🟢 📹 ᴠɪᴇᴡ ᴄᴏɴᴛᴇɴᴛ", callback_data="view_content"),
            InlineKeyboardButton(text="🟡 ⭐ ᴘʀᴇᴍɪᴜᴍ", callback_data="premium")
        )
        builder.row(InlineKeyboardButton(text="⚪ 🏠 ʜᴏᴍᴇ", callback_data="home"))
        return builder.as_markup()
    
    @staticmethod
    def premium_menu(ref_count, required):
        builder = InlineKeyboardBuilder()
        filled = "🟢" * ref_count
        empty = "⚪" * (required - ref_count)
        
        builder.row(InlineKeyboardButton(
            text=f"📊 {filled}{empty} {ref_count}/{required}",
            callback_data="progress"
        ))
        builder.row(InlineKeyboardButton(text="🔵 🔗 ɢᴇᴛ ʀᴇғᴇʀʀᴀʟ ʟɪɴᴋ", callback_data="ref_link"))
        
        if ref_count >= required:
            builder.row(InlineKeyboardButton(text="🟡 🏆 ᴄʟᴀɪᴍ ᴘʀᴇᴍɪᴜᴍ", callback_data="claim"))
        else:
            builder.row(InlineKeyboardButton(
                text=f"🔴 ɴᴇᴇᴅ {required - ref_count} ᴍᴏʀᴇ",
                callback_data="progress"
            ))
        
        builder.row(InlineKeyboardButton(text="⚪ 🏠 ʙᴀᴄᴋ", callback_data="home"))
        return builder.as_markup()
    
    @staticmethod
    def reward_menu(link):
        builder = InlineKeyboardBuilder()
        builder.row(InlineKeyboardButton(text="🟡 🔥 ᴊᴏɪɴ ᴘʀᴇᴍɪᴜᴍ ᴄʜᴀɴɴᴇʟ", url=link))
        builder.row(InlineKeyboardButton(text="⚪ 🏠 ʙᴀᴄᴋ", callback_data="home"))
        return builder.as_markup()
    
    @staticmethod
    def admin_menu():
        builder = InlineKeyboardBuilder()
        builder.row(
            InlineKeyboardButton(text="🔵 📊 ᴅᴀsʜʙᴏᴀʀᴅ", callback_data="ad_dash"),
            InlineKeyboardButton(text="🔵 👥 ᴜsᴇʀs", callback_data="ad_users")
        )
        builder.row(
            InlineKeyboardButton(text="🟢 📢 ʙʀᴏᴀᴅᴄᴀsᴛ", callback_data="ad_broadcast"),
            InlineKeyboardButton(text="🟢 📹 ᴄᴏɴᴛᴇɴᴛ", callback_data="ad_content")
        )
        builder.row(
            InlineKeyboardButton(text="🟣 🔗 ᴄʜᴀɴɴᴇʟs", callback_data="ad_channels"),
            InlineKeyboardButton(text="🟣 ⚙️ sᴇᴛᴛɪɴɢs", callback_data="ad_settings")
        )
        builder.row(
            InlineKeyboardButton(text="🟡 🔍 ʟᴏᴏᴋᴜᴘ", callback_data="ad_lookup"),
            InlineKeyboardButton(text="🟡 📁 ᴇxᴘᴏʀᴛ", callback_data="ad_export")
        )
        builder.row(
            InlineKeyboardButton(text="🔴 🚫 ʙᴀɴ", callback_data="ad_ban"),
            InlineKeyboardButton(text="🔴 🔄 ʀᴇsᴛᴀʀᴛ", callback_data="ad_restart")
        )
        builder.row(InlineKeyboardButton(text="🔴 ❌ ᴄʟᴏsᴇ", callback_data="ad_close"))
        return builder.as_markup()

# ============================================
# RATE LIMITER
# ============================================
class RateLimiter:
    def __init__(self):
        self.users = {}
    
    def check(self, user_id: int) -> bool:
        now = datetime.now().timestamp()
        if user_id in self.users and now - self.users[user_id] < 0.5:
            return False
        self.users[user_id] = now
        if len(self.users) > 1000:
            self.users = {k: v for k, v in self.users.items() if now - v < 60}
        return True

limiter = RateLimiter()

@dp.callback_query()
async def rate_limit(callback: CallbackQuery):
    if not limiter.check(callback.from_user.id):
        await callback.answer("⚡ ᴘʟᴇᴀsᴇ ᴡᴀɪᴛ!", show_alert=True)
        return

# ============================================
# START COMMAND
# ============================================
@dp.message(CommandStart())
async def start_cmd(message: Message):
    user_id = message.from_user.id
    username = message.from_user.username
    first_name = message.from_user.first_name
    
    referrer = None
    args = message.text.split()
    if len(args) > 1:
        for arg in args[1:]:
            if arg.startswith('ref_'):
                try:
                    referrer = int(arg.replace('ref_', ''))
                except:
                    pass
    
    is_new = await db.add_user(user_id, username, first_name, referrer)
    
    # PREMIUM WELCOME WITH CUSTOM EMOJIS
    welcome = f"""
{E.SPARKLES}{E.SPARKLES} <b>ᴡᴇʟᴄᴏᴍᴇ ᴛᴏ ᴘʀᴇᴍɪᴜᴍ ᴄᴏɴᴛᴇɴᴛ ʜᴜʙ</b> {E.SPARKLES}{E.SPARKLES}

{E.GEM} {E.GEM} {E.GEM} {E.GEM} {E.GEM} {E.GEM} {E.GEM} {E.GEM} {E.GEM} {E.GEM}

{E.CROWN} <b>ᴇxᴄʟᴜsɪᴠᴇ ᴀᴄᴄᴇss ᴜɴʟᴏᴄᴋᴇᴅ</b> {E.CROWN}

{E.FIRE} ━━━━━━━━━━━━━━━━━━ {E.FIRE}

{E.STAR} <b>ᴡʜᴀᴛ ᴡᴇ ᴏғғᴇʀ:</b>
  • {E.VIDEO} ᴇxᴄʟᴜsɪᴠᴇ ᴘʀᴇᴍɪᴜᴍ ᴄᴏɴᴛᴇɴᴛ
  • {E.VIDEO} ʜᴅ ᴠɪᴅᴇᴏs & ᴘʜᴏᴛᴏs
  • {E.LIGHTNING} ᴅᴀɪʟʏ ᴜᴘᴅᴀᴛᴇs
  • {E.ROCKET} ɪɴsᴛᴀɴᴛ ᴅᴇʟɪᴠᴇʀʏ

{E.LOCK} <b>ʀᴇǫᴜɪʀᴇᴍᴇɴᴛs:</b>
  • {E.CHANNEL} ᴊᴏɪɴ ᴀʟʟ 5 ᴄʜᴀɴɴᴇʟs
  • {E.VERIFIED} ᴄᴏᴍᴘʟᴇᴛᴇ ᴠᴇʀɪғɪᴄᴀᴛɪᴏɴ
  • 🔞 18+ ʏᴇᴀʀs ᴏʟᴅ

{E.FIRE} ━━━━━━━━━━━━━━━━━━ {E.FIRE}

{E.ROCKET} <b>ʀᴇᴀᴅʏ ᴛᴏ ᴜɴʟᴏᴄᴋ ᴇxᴄʟᴜsɪᴠᴇ ᴄᴏɴᴛᴇɴᴛ?</b>
"""
    await message.answer(welcome, reply_markup=Keyboards.start_menu(), parse_mode="HTML")

# ============================================
# HOME
# ============================================
@dp.callback_query(F.data == "home")
async def home_callback(callback: CallbackQuery):
    await callback.message.edit_text(
        f"{E.HOME} <b>ᴍᴀɪɴ ᴍᴇɴᴜ</b>",
        reply_markup=Keyboards.start_menu(),
        parse_mode="HTML"
    )
    await callback.answer("✅ ʜᴏᴍᴇ")

# ============================================
# CHANNELS
# ============================================
@dp.callback_query(F.data == "channels")
async def channels_callback(callback: CallbackQuery):
    await callback.message.edit_text(
        f"""
{E.SPARKLES} <b>ᴘʀᴇᴍɪᴜᴍ ᴄʜᴀɴɴᴇʟ ᴀᴄᴄᴇss</b> {E.SPARKLES}

{E.LOCK} ━━━━━━━━━━━━━━━━━━ {E.LOCK}

⚠️ <b>ᴊᴏɪɴ ᴀʟʟ 5 ᴄʜᴀɴɴᴇʟs!</b>

🔴 ᴊᴏɪɴ ᴇᴀᴄʜ ᴄʜᴀɴɴᴇʟ ʙᴇʟᴏᴡ
🟢 ᴛʜᴇɴ ᴄʟɪᴄᴋ ᴠᴇʀɪғʏ

{E.FIRE} ━━━━━━━━━━━━━━━━━━ {E.FIRE}

{E.GEM} <b>ᴘʀᴇᴍɪᴜᴍ ᴄᴏɴᴛᴇɴᴛ ᴀᴡᴀɪᴛs!</b> {E.GEM}
""",
        reply_markup=Keyboards.channels_menu(config.REQUIRED_CHANNELS),
        parse_mode="HTML"
    )
    await callback.answer()

# ============================================
# VERIFY JOIN
# ============================================
@dp.callback_query(F.data == "verify")
async def verify_callback(callback: CallbackQuery, bot: Bot):
    user_id = callback.from_user.id
    all_joined = True
    not_joined = []
    
    await callback.answer(f"{E.LIGHTNING} ᴄʜᴇᴄᴋɪɴɢ ᴍᴇᴍʙᴇʀsʜɪᴘs...")
    
    for i, ch in enumerate(config.REQUIRED_CHANNELS, 1):
        try:
            if ch['type'] == 'public' and ch['username']:
                member = await bot.get_chat_member(ch['username'], user_id)
                if member.status in ['left', 'kicked']:
                    all_joined = False
                    not_joined.append(i)
        except:
            all_joined = False
            not_joined.append(i)
    
    if all_joined:
        await db.update_verification(user_id, True)
        user = await db.get_user(user_id)
        if user and user[4]:
            await db.validate_referral(user[4], user_id)
        
        await callback.message.edit_text(
            f"""
{E.PARTY}{E.PARTY} <b>ᴠᴇʀɪғɪᴄᴀᴛɪᴏɴ sᴜᴄᴄᴇssғᴜʟ!</b> {E.PARTY}{E.PARTY}

{E.GEM} ━━━━━━━━━━━━━━━━━━ {E.GEM}

{E.TROPHY} <b>ᴄᴏɴɢʀᴀᴛᴜʟᴀᴛɪᴏɴs!</b>

{E.UNLOCK} ᴀʟʟ ᴄʜᴀɴɴᴇʟs ᴊᴏɪɴᴇᴅ!
{E.STAR} ᴘʀᴇᴍɪᴜᴍ ᴄᴏɴᴛᴇɴᴛ ᴜɴʟᴏᴄᴋᴇᴅ!

{E.FIRE} <b>ᴇɴᴊᴏʏ ᴇxᴄʟᴜsɪᴠᴇ ᴀᴄᴄᴇss!</b> {E.FIRE}
""",
            reply_markup=Keyboards.verified_menu(),
            parse_mode="HTML"
        )
    else:
        channels_list = "\n".join([f"❌ ᴄʜᴀɴɴᴇʟ {i}" for i in not_joined])
        await callback.answer(
            f"❌ ɴᴏᴛ ᴊᴏɪɴᴇᴅ:\n\n{channels_list}",
            show_alert=True
        )

# ============================================
# UNLOCK CONTENT
# ============================================
@dp.callback_query(F.data == "unlock")
async def unlock_callback(callback: CallbackQuery):
    user = await db.get_user(callback.from_user.id)
    if not user or not user[5]:
        await callback.message.edit_text(
            f"""
{E.LOCK} <b>ᴄᴏɴᴛᴇɴᴛ ʟᴏᴄᴋᴇᴅ</b>

{E.FIRE} ━━━━━━━━━━━━━━━━━━ {E.FIRE}

⚠️ ʏᴏᴜ ᴍᴜsᴛ ᴊᴏɪɴ ᴀʟʟ ᴄʜᴀɴɴᴇʟs ғɪʀsᴛ!

ᴄʟɪᴄᴋ ʙᴇʟᴏᴡ ᴛᴏ ᴊᴏɪɴ:
""",
            reply_markup=Keyboards.channels_menu(config.REQUIRED_CHANNELS),
            parse_mode="HTML"
        )
    else:
        await callback.message.edit_text(
            f"{E.VERIFIED} <b>ᴠᴇʀɪғɪᴇᴅ!</b>\n\n{E.ROCKET} ᴀᴄᴄᴇssɪɴɢ ᴄᴏɴᴛᴇɴᴛ...",
            reply_markup=Keyboards.verified_menu(),
            parse_mode="HTML"
        )
    await callback.answer()

# ============================================
# PREMIUM CONTENT
# ============================================
@dp.callback_query(F.data == "premium")
async def premium_callback(callback: CallbackQuery):
    user_id = callback.from_user.id
    ref_count = await db.get_referral_count(user_id)
    required = config.REFERRAL_REQUIREMENT
    progress_bar = "🟢" * ref_count + "⚪" * (required - ref_count)
    status = "✅ ǫᴜᴀʟɪғɪᴇᴅ!" if ref_count >= required else f"❌ ɴᴇᴇᴅ {required - ref_count} ᴍᴏʀᴇ"
    
    await callback.message.edit_text(
        f"""
{E.STAR} <b>ᴘʀᴇᴍɪᴜᴍ ᴀᴄᴄᴇss</b> {E.STAR}

{E.GEM} ━━━━━━━━━━━━━━━━━━ {E.GEM}

👥 <b>ʀᴇғᴇʀʀᴀʟ ᴘʀᴏɢʀᴇss</b>

{progress_bar}

📊 <b>sᴛᴀᴛᴜs:</b> {ref_count}/{required} ʀᴇғᴇʀʀᴀʟs
🎯 <b>sᴛᴀᴛᴜs:</b> {status}

{E.GEM} ━━━━━━━━━━━━━━━━━━ {E.GEM}

{E.GIFT} <b>ɪɴᴠɪᴛᴇ ғʀɪᴇɴᴅs ᴛᴏ ᴇᴀʀɴ ᴘʀᴇᴍɪᴜᴍ!</b>
""",
        reply_markup=Keyboards.premium_menu(ref_count, required),
        parse_mode="HTML"
    )
    await callback.answer()

# ============================================
# REFERRAL LINK
# ============================================
@dp.callback_query(F.data == "ref_link")
async def ref_link_callback(callback: CallbackQuery, bot: Bot):
    user_id = callback.from_user.id
    bot_info = await bot.get_me()
    link = f"https://t.me/{bot_info.username}?start=ref_{user_id}"
    
    await callback.message.edit_text(
        f"""
{E.GIFT} <b>ʏᴏᴜʀ ʀᴇғᴇʀʀᴀʟ ʟɪɴᴋ</b> {E.GIFT}

{E.FIRE} ━━━━━━━━━━━━━━━━━━ {E.FIRE}

<code>{link}</code>

{E.FIRE} ━━━━━━━━━━━━━━━━━━ {E.FIRE}

{E.ROCKET} sʜᴀʀᴇ ᴛʜɪs ʟɪɴᴋ ᴡɪᴛʜ ғʀɪᴇɴᴅs!
{E.MONEY} ᴇᴀᴄʜ ᴠᴀʟɪᴅ ʀᴇғᴇʀʀᴀʟ ʙʀɪɴɢs ʏᴏᴜ ᴄʟᴏsᴇʀ ᴛᴏ ᴘʀᴇᴍɪᴜᴍ!
""",
        reply_markup=Keyboards.premium_menu(
            await db.get_referral_count(user_id),
            config.REFERRAL_REQUIREMENT
        ),
        parse_mode="HTML"
    )
    await callback.answer("🔗 ʟɪɴᴋ ɢᴇɴᴇʀᴀᴛᴇᴅ!")

# ============================================
# CLAIM REWARD
# ============================================
@dp.callback_query(F.data == "claim")
async def claim_callback(callback: CallbackQuery):
    user_id = callback.from_user.id
    ref_count = await db.get_referral_count(user_id)
    
    if ref_count < config.REFERRAL_REQUIREMENT:
        await callback.answer(f"❌ ɴᴇᴇᴅ {config.REFERRAL_REQUIREMENT - ref_count} ᴍᴏʀᴇ ʀᴇғᴇʀʀᴀʟs!", show_alert=True)
        return
    
    user = await db.get_user(user_id)
    if user and user[4]:
        await callback.answer("✅ ᴀʟʀᴇᴀᴅʏ ᴄʟᴀɪᴍᴇᴅ!", show_alert=True)
        return
    
    await db.claim_reward(user_id)
    
    await callback.message.edit_text(
        f"""
{E.PARTY}{E.PARTY} <b>ᴄᴏɴɢʀᴀᴛᴜʟᴀᴛɪᴏɴs!</b> {E.PARTY}{E.PARTY}

{E.GEM}{E.GEM}{E.GEM}{E.GEM}{E.GEM}{E.GEM}{E.GEM}{E.GEM}{E.GEM}{E.GEM}

{E.TROPHY} <b>ᴘʀᴇᴍɪᴜᴍ ᴀᴄᴄᴇss ᴜɴʟᴏᴄᴋᴇᴅ!</b> {E.TROPHY}

{E.FIRE} <b>ʏᴏᴜ'ᴠᴇ ᴇᴀʀɴᴇᴅ ɪᴛ!</b> {E.FIRE}

{E.CROWN} ᴄʟɪᴄᴋ ᴛʜᴇ ʙᴜᴛᴛᴏɴ ʙᴇʟᴏᴡ ᴛᴏ ᴊᴏɪɴ ᴛʜᴇ ᴘʀᴇᴍɪᴜᴍ ᴄʜᴀɴɴᴇʟ!

{E.GEM} <b>ᴇxᴄʟᴜsɪᴠᴇ ᴄᴏɴᴛᴇɴᴛ ᴀᴡᴀɪᴛs ʏᴏᴜ!</b> {E.GEM}
""",
        reply_markup=Keyboards.reward_menu(config.PREMIUM_CHANNEL_LINK),
        parse_mode="HTML"
    )
    await callback.answer("🎉 ᴄᴏɴɢʀᴀᴛᴜʟᴀᴛɪᴏɴs!")

# ============================================
# PROFILE
# ============================================
@dp.callback_query(F.data == "profile")
async def profile_callback(callback: CallbackQuery):
    user = await db.get_user(callback.from_user.id)
    ref_count = await db.get_referral_count(callback.from_user.id)
    
    if user:
        progress = "🟢" * min(ref_count, config.REFERRAL_REQUIREMENT) + "⚪" * max(0, config.REFERRAL_REQUIREMENT - ref_count)
        reward = f"{E.VERIFIED} ᴄʟᴀɪᴍᴇᴅ" if user[4] else "❌ ɴᴏᴛ ᴄʟᴀɪᴍᴇᴅ"
        verified = f"{E.VERIFIED} ʏᴇs" if user[5] else "❌ ɴᴏ"
        
        await callback.message.edit_text(
            f"""
{E.CROWN} <b>ʏᴏᴜʀ ᴘʀᴇᴍɪᴜᴍ ᴘʀᴏғɪʟᴇ</b> {E.CROWN}

{E.GEM} ━━━━━━━━━━━━━━━━━━ {E.GEM}

🆔 <b>ᴜsᴇʀ ɪᴅ:</b> <code>{user[0]}</code>
{E.PROFILE} <b>ᴜsᴇʀɴᴀᴍᴇ:</b> @{user[1] or 'N/A'}

{E.GEM} ━━━━━━━━━━━━━━━━━━ {E.GEM}

{E.GIFT} <b>ʀᴇғᴇʀʀᴀʟs:</b> {ref_count}/{config.REFERRAL_REQUIREMENT}
{progress}

{E.GEM} ━━━━━━━━━━━━━━━━━━ {E.GEM}

{E.TROPHY} <b>ʀᴇᴡᴀʀᴅ:</b> {reward}
{E.VERIFIED} <b>ᴠᴇʀɪғɪᴇᴅ:</b> {verified}
📅 <b>ᴊᴏɪɴᴇᴅ:</b> {user[8] or 'N/A'}

{E.GEM} ━━━━━━━━━━━━━━━━━━ {E.GEM}
""",
            reply_markup=Keyboards.start_menu(),
            parse_mode="HTML"
        )
    await callback.answer()

# ============================================
# HELP
# ============================================
@dp.callback_query(F.data == "help")
async def help_callback(callback: CallbackQuery):
    await callback.message.edit_text(
        f"""
{E.INFO} <b>ʜᴇʟᴘ & ɢᴜɪᴅᴇ</b> {E.INFO}

{E.GEM} ━━━━━━━━━━━━━━━━━━ {E.GEM}

{E.STAR} <b>ʜᴏᴡ ᴛᴏ ᴜɴʟᴏᴄᴋ:</b>

1️⃣ ᴄʟɪᴄᴋ "🟢 ᴜɴʟᴏᴄᴋ ᴄᴏɴᴛᴇɴᴛ"
2️⃣ ᴊᴏɪɴ ᴀʟʟ 5 ᴄʜᴀɴɴᴇʟs
3️⃣ ᴄʟɪᴄᴋ "🟢 ᴠᴇʀɪғʏ ᴊᴏɪɴ"
4️⃣ ᴇɴᴊᴏʏ ᴘʀᴇᴍɪᴜᴍ ᴄᴏɴᴛᴇɴᴛ!

{E.GEM} ━━━━━━━━━━━━━━━━━━ {E.GEM}

{E.TROPHY} <b>ᴘʀᴇᴍɪᴜᴍ ᴀᴄᴄᴇss:</b>

👥 ɪɴᴠɪᴛᴇ {config.REFERRAL_REQUIREMENT} ғʀɪᴇɴᴅs
{E.VERIFIED} ᴛʜᴇʏ ᴍᴜsᴛ ᴊᴏɪɴ ᴄʜᴀɴɴᴇʟs
{E.GIFT} ᴜɴʟᴏᴄᴋ ᴘʀᴇᴍɪᴜᴍ ʀᴇᴡᴀʀᴅs

{E.GEM} ━━━━━━━━━━━━━━━━━━ {E.GEM}

📞 <b>sᴜᴘᴘᴏʀᴛ:</b> @ʏᴏᴜʀsᴜᴘᴘᴏʀᴛ
""",
        reply_markup=Keyboards.start_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

# ============================================
# VIEW CONTENT
# ============================================
@dp.callback_query(F.data == "view_content")
async def view_content(callback: CallbackQuery):
    user = await db.get_user(callback.from_user.id)
    if not user or not user[5]:
        await callback.answer("⚠️ ᴠᴇʀɪғʏ ғɪʀsᴛ!", show_alert=True)
        return
    
    content = await db.get_all_content()
    if not content:
        await callback.answer("📭 ɴᴏ ᴄᴏɴᴛᴇɴᴛ ʏᴇᴛ!", show_alert=True)
        return
    
    await callback.message.edit_text(
        f"📹 <b>ᴀᴠᴀɪʟᴀʙʟᴇ ᴄᴏɴᴛᴇɴᴛ</b>\n\n📊 ᴛᴏᴛᴀʟ: {len(content)}\n\nᴄʜᴏᴏsᴇ ᴀ ᴄᴀᴛᴇɢᴏʀʏ:",
        reply_markup=Keyboards.verified_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

# ============================================
# ADMIN PANEL
# ============================================
@dp.message(Command("admin"))
async def admin_cmd(message: Message):
    if message.from_user.id != config.ADMIN_ID:
        return await message.answer("⛔ ᴜɴᴀᴜᴛʜᴏʀɪᴢᴇᴅ!")
    
    await message.answer(
        f"""
{E.CROWN} <b>ᴀᴅᴍɪɴ ᴄᴏɴᴛʀᴏʟ ᴘᴀɴᴇʟ</b> {E.CROWN}

{E.FIRE} ━━━━━━━━━━━━━━━━━━ {E.FIRE}

ᴡᴇʟᴄᴏᴍᴇ, ᴀᴅᴍɪɴ!

ᴄʜᴏᴏsᴇ ᴀɴ ᴏᴘᴛɪᴏɴ ʙᴇʟᴏᴡ:
""",
        reply_markup=Keyboards.admin_menu(),
        parse_mode="HTML"
    )

@dp.callback_query(F.data == "ad_dash")
async def admin_dashboard(callback: CallbackQuery):
    if callback.from_user.id != config.ADMIN_ID:
        return await callback.answer("⛔ ᴜɴᴀᴜᴛʜᴏʀɪᴢᴇᴅ!", show_alert=True)
    
    total = await db.get_total_users()
    verified = await db.get_verified_users()
    today = await db.get_today_users()
    
    await callback.message.edit_text(
        f"""
{E.STAR} <b>ᴅᴀsʜʙᴏᴀʀᴅ</b> {E.STAR}

{E.GEM} ━━━━━━━━━━━━━━━━━━ {E.GEM}

👥 <b>ᴛᴏᴛᴀʟ ᴜsᴇʀs:</b> {total}
{E.VERIFIED} <b>ᴠᴇʀɪғɪᴇᴅ:</b> {verified}
📈 <b>ᴛᴏᴅᴀʏ:</b> {today}

{E.GEM} ━━━━━━━━━━━━━━━━━━ {E.GEM}
""",
        reply_markup=Keyboards.admin_menu(),
        parse_mode="HTML"
    )
    await callback.answer()

@dp.callback_query(F.data == "ad_close")
async def admin_close(callback: CallbackQuery):
    await callback.message.delete()
    await callback.answer()

# ============================================
# MAIN
# ============================================
async def main():
    if not config.BOT_TOKEN:
        logger.error("❌ BOT_TOKEN not set!")
        sys.exit(1)
    
    bot = Bot(token=config.BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    
    await bot.set_my_commands([
        BotCommand(command="start", description="🚀 Start the bot"),
        BotCommand(command="admin", description="👑 Admin panel"),
    ])
    
    logger.info("✅ Premium Bot Started!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())