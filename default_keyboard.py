# from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
#
# button = KeyboardButton(text="start")
# button2 = KeyboardButton(text="help")
# button3 = KeyboardButton(text="photo")
# rkm = ReplyKeyboardMarkup(
#     keyboard=[
#         [button, button2, button3]
#     ],
#     resize_keyboard=True
# )




from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def main_keyboard():
    button = KeyboardButton(text="/start")
    button2 = KeyboardButton(text="/help")
    button3 = KeyboardButton(text="About me")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2, button3]
        ],
        resize_keyboard=True
    )
    return rkm


def about_keyboard():
    button = KeyboardButton(text="Fullname")
    button2 = KeyboardButton(text="photo")
    button3 = KeyboardButton(text="Job")
    button4 = KeyboardButton(text="back")
    rkm = ReplyKeyboardMarkup(
        keyboard=[
            [button, button2, button3],
            [button4]
        ],
        resize_keyboard=True
    )
    return rkm
