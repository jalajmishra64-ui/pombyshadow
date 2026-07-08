import os
from dataclasses import dataclass, field
from typing import List, Dict, Optional
from dotenv import load_dotenv

load_dotenv()

@dataclass
class BotConfig:
    BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
    ADMIN_ID: int = int(os.getenv("ADMIN_ID", "7984167671"))
    DATABASE_PATH: str = os.getenv("DATABASE_PATH", "bot.db")
    REFERRAL_REQUIREMENT: int = int(os.getenv("REFERRAL_REQUIREMENT", "5"))
    PREMIUM_CHANNEL_LINK: str = os.getenv("PREMIUM_CHANNEL_LINK", "https://t.me/+PvmoOQO3uJ00MGQ1")
    
    REQUIRED_CHANNELS: List[Dict] = field(default_factory=list)
    
    def __post_init__(self):
        if not self.REQUIRED_CHANNELS:
            self.REQUIRED_CHANNELS = [
                {
                    "type": "public",
                    "username": os.getenv("CHANNEL_1_USERNAME", "@channel1"),
                    "invite_link": None,
                    "name": "Channel 1"
                },
                {
                    "type": "public",
                    "username": os.getenv("CHANNEL_2_USERNAME", "@channel2"),
                    "invite_link": None,
                    "name": "Channel 2"
                },
                {
                    "type": "private",
                    "username": None,
                    "invite_link": os.getenv("CHANNEL_3_INVITE_LINK", ""),
                    "name": "Channel 3"
                },
                {
                    "type": "private",
                    "username": None,
                    "invite_link": os.getenv("CHANNEL_4_INVITE_LINK", ""),
                    "name": "Channel 4"
                },
                {
                    "type": "private",
                    "username": None,
                    "invite_link": os.getenv("CHANNEL_5_INVITE_LINK", ""),
                    "name": "Channel 5"
                },
            ]

config = BotConfig()