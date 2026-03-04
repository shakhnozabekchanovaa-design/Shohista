from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

INSTAGRAM = "Instagram Downloader"
YOUTUBE = "YouTube Downloader"
PINTEREST = "Pinterest Downloader"
BACK = "⬅️ Orqaga"

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text=INSTAGRAM)],
        [KeyboardButton(text=YOUTUBE)],
        [KeyboardButton(text=PINTEREST)]
    ],
    resize_keyboard=True
)

back_button = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text=BACK)]
    ],
    resize_keyboard=True
)

