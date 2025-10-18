# from aiogram import Bot, Dispatcher, types, F
# from aiogram.filters import Command
# import asyncio
# from default_keyboard import rkm
#
# API_TOKEN = "8237490463:AAGz-dzLMfbW5mJX4Mh6kbyoHCPpJA7VZns"
# bot = Bot(token=API_TOKEN)
# dp = Dispatcher()
# photo = "https://robocontest.uz/storage/uploads/profile/22107aGFtonSfMNqJptFxe1z8jAJt.jpg"
#
#
# @dp.message(Command('start'))
# async def send_message(message: types.Message):
#     await message.answer("Salom wikipedia botiga xush kelibsiz",
#                          reply_markup=rkm)
#
#
# @dp.message(F.tex =='help')
# async def send_message(message: types.Message):
#     await message.answer(text="Qanday yordam bera olaman")
#
#
# @dp.message(F.text == "photo")
# async def send_message(message: types.Message):
#     await message.answer_photo(photo=photo)
#
#
# async def main():
#     await dp.start_polling(bot)
#
#
# if __name__ == '__main__':
#     asyncio.run(main())






from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
import asyncio
from default_keyboard import main_keyboard, about_keyboard

API_TOKEN = "8237490463:AAGz-dzLMfbW5mJX4Mh6kbyoHCPpJA7VZns"
bot = Bot(token=API_TOKEN)
dp = Dispatcher()
photo = "https://robocontest.uz/storage/uploads/profile/22107aGFtonSfMNqJptFxe1z8jAJt.jpg"


@dp.message(Command('start'))
async def send_message(message: types.Message):
    await message.answer("Salom wikipedia botiga xush kelibsiz",
                         reply_markup=main_keyboard())


@dp.message(Command('help'))
async def send_message(message: types.Message):
    await message.answer("Qanday yordam bera olaman")


@dp.message(F.text == "About me")
async def send_message(message: types.Message):
    await message.answer(text="Men haqimda ma'lumot",
                         reply_markup=about_keyboard())

@dp.message(F.text == "Fullname")
async def send_message(message: types.Message):
    await message.answer(text="Vohidxoja")

@dp.message(F.text == "photo")
async def send_message(message: types.Message):
    await message.answer_photo(photo=photo)

@dp.message(F.text == "Job")
async def send_message(message: types.Message):
    await message.answer(text="IT")

    @dp.message(F.text == "back")
    async def send_message(message: types.Message):
        await message.answer(text="Men haqimda ma'lumot",
                             reply_markup=main_keyboard())

async def main():
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())
