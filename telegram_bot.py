import logging
import asyncio
from aiogram.types import Message
from aiogram import Bot, Dispatcher, F
from aiogram.filters.command import CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.types import ReplyKeyboardRemove
from configg import bot_token,admin_id,kanal_id
from state import Hobby
from button import menu,contact_button,confirm_keyboard

bot = Bot(token=bot_token)
dp = Dispatcher()
logging.basicConfig(level=logging.INFO)


@dp.message(CommandStart())
async def StartBot(message: Message,state: FSMContext):
    await message.answer(f"Assalomu aleykum {message.from_user.full_name}😊\n\nUstozShogird kanalining botiga xush kelibsiz!\nAgar sizga sherik kerak bo`lsa,iltimos to`liq ism familiyangizni kiriting: ")
    await state.set_state(Hobby.name)

@dp.message(F.text,Hobby.name)
async def Namebot(message:Message,state: FSMContext):
    ism=message.text
    await state.update_data({'ism':ism})
    await message.answer(f"📚Texnologiya\n\nTalab qilinadigan texnologiyalarni kiriting?\nTexnologiya nomlarini vergul bilan ajrating.\nMasalan,\nJava,C++,C#")
    await state.set_state(Hobby.texnologiya)

@dp.message(F.text, Hobby.texnologiya)
async def tech_handler(message: Message, state: FSMContext):
    await state.update_data({'Texnologiya': message.text})
    await message.answer("📞 Aloqa:\n\nBog`lanish uchun raqamingizni kiriting?",reply_markup=contact_button)
    await state.set_state(Hobby.aloqa)

@dp.message(F.contact,Hobby.aloqa)
async def Aloqabot(message:Message,state: FSMContext):
    nomer=message.contact.phone_number
    await state.update_data({'Telefon raqami': message.contact.phone_number})
    await message.answer(f"🌐 Hudud:\n\nQaysi hududdansiz?\nViloyat nomi,Toshkent shahar yoki Respublikani kiriting")
    await state.set_state(Hobby.location)

@dp.message(F.text, Hobby.location)
async def Hududbot(message: Message, state: FSMContext):
    await state.update_data({'Hudud': message.text})
    await message.answer("💰 Narxi:\n\nTo‘lov qilasizmi yoki Tekinmi?\nKerak bo‘lsa summani kiriting?")
    await state.set_state(Hobby.price)

@dp.message(F.text, Hobby.price)
async def Narxbot(message: Message, state: FSMContext):
    await state.update_data({'Narxi': message.text})
    await message.answer("👨🏻‍💻 Kasbi:\n\nIshlaysizmi yoki o‘qiysizmi?\nMasalan:Talaba")
    await state.set_state(Hobby.Job)

@dp.message(F.text, Hobby.Job)
async def Jobbot(message: Message, state: FSMContext):
    await state.update_data({'Kasbi': message.text})
    await message.answer("🕰 Murojaat qilish vaqti:\n\nQaysi vaqtda murojaat qilish mumkin?\nMasalan: 9:00 - 18:00")
    await state.set_state(Hobby.Murojaat_qilish_vaqti)

@dp.message(F.text, Hobby.Murojaat_qilish_vaqti)
async def Vaqtbot(message: Message, state: FSMContext):
    await state.update_data({'Murojaat qilish vaqti': message.text})
    await message.answer("🔎 Maqsad:\n\nMaqsadingizni qisqacha yozib bering")
    await state.set_state(Hobby.Maqsad)

@dp.message(F.text, Hobby.Maqsad)
async def Maqsadbot(message: Message, state: FSMContext):
    await state.update_data({'Maqsad': message.text})
    await message.answer("Barcha ma'lumotlar to‘g‘rimi?",reply_markup=confirm_keyboard)
    await state.set_state(Hobby.confirm)

@dp.message(F.text == "Ha", Hobby.confirm)
async def confirm_yes(message: Message, state: FSMContext):
    data = await state.get_data()

    telegram_username = (
        f"@{message.from_user.username}"
        if message.from_user.username
        else "Username yo‘q"
    )
    text = f"""Sherik kerak:
🥇 Sherik: {data.get('ism')}
📚 Texnologiya: {data.get('Texnologiya')}
📱 Telegram: {telegram_username}
📞 Aloqa: {data.get('Telefon raqami')}
🌐 Hudud: {data.get('Hudud')}
💰 Narxi: {data.get('Narxi')}
👨🏻‍💻 Kasbi: {data.get('Kasbi')}
⏰ Murojaat qilish vaqti: {data.get('Murojaat qilish vaqti')}
🔎 Maqsad: {data.get('Maqsad')}
"""
    await bot.send_message(kanal_id, text)
    await message.answer("✅ Arizangiz kanalga yuborildi!\n""Arizangizni shu kanaldan topasiz\n"f"{kanal_id}",reply_markup=ReplyKeyboardRemove())
    await state.clear()

@dp.message(F.text == "Yo‘q", Hobby.confirm)
async def confirm_no(message: Message, state: FSMContext):
    await message.answer("Qabul qilinmadi.",reply_markup=ReplyKeyboardRemove())
    await state.clear()

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    
    try:
        asyncio.run(main())
    except:
        print("tugadi")
