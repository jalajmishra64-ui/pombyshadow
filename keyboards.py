from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder
from typing import List

class Keyboards:
    """Premium Keyboards with Colored Buttons"""
    
    @staticmethod
    def start_menu():
        builder = InlineKeyboardBuilder()
        builder.row(
            InlineKeyboardButton(text="🟢 🔞 ᴜɴʟᴏᴄᴋ ᴄᴏɴᴛᴇɴᴛ", callback_data="unlock"),
            InlineKeyboardButton(text="🔴 📢 ᴊᴏɪɴ ᴄʜᴀɴɴᴇʟs", callback_data="channels")
        )
        builder.row(
            InlineKeyboardButton(text="🟡 ⭐ ᴘʀᴇᴍɪᴜᴍ ᴄᴏɴᴛᴇɴᴛ", callback_data="premium"),
            InlineKeyboardButton(text="🔵 ℹ️ ʜᴇʟᴘ & ɪɴғᴏ", callback_data="help")
        )
        builder.row(
            InlineKeyboardButton(text="🟣 👤 ᴍʏ ᴘʀᴏғɪʟᴇ", callback_data="profile")
        )
        return builder.as_markup()
    
    @staticmethod
    def channels_menu(channels: List[dict]):
        builder = InlineKeyboardBuilder()
        builder.row(InlineKeyboardButton(
            text="✨ ᴊᴏɪɴ ᴀʟʟ ᴄʜᴀɴɴᴇʟs ᴛᴏ ᴄᴏɴᴛɪɴᴜᴇ ✨",
            callback_data="header"
        ))
        
        colors = ["🔴", "🟠", "🟡", "🟢", "🔵"]
        for i, ch in enumerate(channels):
            url = f"https://t.me/{ch['username'].replace('@', '')}" if ch.get('username') else ch.get('invite_link', 'https://t.me/')
            builder.row(InlineKeyboardButton(
                text=f"{colors[i]} 📢 ᴊᴏɪɴ ᴄʜᴀɴɴᴇʟ {i+1}",
                url=url
            ))
        
        builder.row(InlineKeyboardButton(text="🟢 ✅ ᴠᴇʀɪғʏ ᴊᴏɪɴ", callback_data="verify"))
        builder.row(InlineKeyboardButton(text="⚪ 🏠 ʙᴀᴄᴋ ᴛᴏ ʜᴏᴍᴇ", callback_data="home"))
        return builder.as_markup()
    
    @staticmethod
    def verified_menu():
        builder = InlineKeyboardBuilder()
        builder.row(
            InlineKeyboardButton(text="🟢 🎥 ᴠɪᴇᴡ ᴠɪᴅᴇᴏs", callback_data="view_content"),
            InlineKeyboardButton(text="🟢 🖼 ᴠɪᴇᴡ ᴘʜᴏᴛᴏs", callback_data="view_photos")
        )
        builder.row(InlineKeyboardButton(text="🟡 💎 ᴘʀᴇᴍɪᴜᴍ ᴄᴏɴᴛᴇɴᴛ", callback_data="premium"))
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
    def premium_menu(ref_count: int, required: int):
        builder = InlineKeyboardBuilder()
        filled = "🟢" * ref_count
        empty = "⚪" * (required - ref_count)
        
        builder.row(InlineKeyboardButton(
            text=f"📊 {filled}{empty} {ref_count}/{required}",
            callback_data="progress"
        ))
        builder.row(InlineKeyboardButton(
            text="🔵 🔗 ɢᴇᴛ ʀᴇғᴇʀʀᴀʟ ʟɪɴᴋ",
            callback_data="ref_link"
        ))
        builder.row(InlineKeyboardButton(
            text="🟣 📤 sʜᴀʀᴇ ᴡɪᴛʜ ғʀɪᴇɴᴅs",
            switch_inline_query=f"Join and earn premium! 🎉"
        ))
        
        if ref_count >= required:
            builder.row(InlineKeyboardButton(
                text="🟡 🏆 ᴄʟᴀɪᴍ ᴘʀᴇᴍɪᴜᴍ ᴀᴄᴄᴇss",
                callback_data="claim"
            ))
        else:
            needed = required - ref_count
            builder.row(InlineKeyboardButton(
                text=f"🔴 ɴᴇᴇᴅ {needed} ᴍᴏʀᴇ ʀᴇғᴇʀʀᴀʟs",
                callback_data="progress"
            ))
        
        builder.row(InlineKeyboardButton(text="⚪ 🏠 ʙᴀᴄᴋ", callback_data="home"))
        return builder.as_markup()
    
    @staticmethod
    def reward_menu(link: str):
        builder = InlineKeyboardBuilder()
        builder.row(InlineKeyboardButton(
            text="🟡 🔥 ᴊᴏɪɴ ᴘʀᴇᴍɪᴜᴍ ᴄʜᴀɴɴᴇʟ",
            url=link
        ))
        builder.row(InlineKeyboardButton(
            text="🟣 🎉 sʜᴀʀᴇ sᴜᴄᴄᴇss",
            switch_inline_query="I just unlocked premium! 🏆"
        ))
        builder.row(InlineKeyboardButton(text="⚪ 🏠 ʙᴀᴄᴋ", callback_data="home"))
        return builder.as_markup()
    
    @staticmethod
    def profile_menu():
        builder = InlineKeyboardBuilder()
        builder.row(
            InlineKeyboardButton(text="🔵 🔗 ʀᴇғᴇʀʀᴀʟ ʟɪɴᴋ", callback_data="ref_link"),
            InlineKeyboardButton(text="🟡 ⭐ ᴘʀᴇᴍɪᴜᴍ", callback_data="premium")
        )
        builder.row(
            InlineKeyboardButton(text="🟣 📊 sᴛᴀᴛɪsᴛɪᴄs", callback_data="stats"),
            InlineKeyboardButton(text="⚪ 🏠 ʜᴏᴍᴇ", callback_data="home")
        )
        return builder.as_markup()
    
    @staticmethod
    def help_menu():
        builder = InlineKeyboardBuilder()
        builder.row(
            InlineKeyboardButton(text="🔴 📢 ᴊᴏɪɴ ᴄʜᴀɴɴᴇʟs", callback_data="channels"),
            InlineKeyboardButton(text="🔵 ❓ ғᴀǫ", callback_data="faq")
        )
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
            InlineKeyboardButton(text="🟡 📁 ᴇxᴘᴏʀᴛ ᴄsᴠ", callback_data="ad_export")
        )
        builder.row(
            InlineKeyboardButton(text="🔴 🚫 ʙᴀɴ ᴜsᴇʀ", callback_data="ad_ban"),
            InlineKeyboardButton(text="🔴 🔄 ʀᴇsᴛᴀʀᴛ", callback_data="ad_restart")
        )
        builder.row(InlineKeyboardButton(text="🔴 ❌ ᴄʟᴏsᴇ ᴘᴀɴᴇʟ", callback_data="ad_close"))
        return builder.as_markup()