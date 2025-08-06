import logging
import os
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
from dotenv import load_dotenv

load_dotenv(encoding='utf-8')
TOKEN = os.getenv('TELEGRAM_TOKEN')
print('Токен:', TOKEN)
if not TOKEN:
    print('Ошибка: токен не найден! Проверьте .env файл.')

print("Файл bot.py запущен")
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# Сообщения для этапов воронки
WELCOME = (
    'Привет! Я бот-аудитор профилей и воронок продаж.\n\n'
    'Что я умею:\n'
    '— Провожу аудит профиля\n'
    '— Анализирую воронки продаж\n'
    '— Даю советы по увеличению заказов\n'
    '— Делюcь полезными статьями и кейсами\n'
    '— Помогаю выделиться среди конкурентов\n'
)
GUIDE = (
    'Бесплатный гайд: «5 ошибок в профиле, которые мешают продажам»\n'
    '1. Нет четкого позиционирования\n'
    '2. Слабое описание услуг\n'
    '3. Нет отзывов\n'
    '4. Не оформлены актуальные\n'
    '5. Нет призыва к действию\n\n'
    'Проверь свой профиль по этому гайду!'
)
WAIT_TIPS = 'Через 5 секунд расскажу, что можно улучшить. Нажми кнопку, чтобы получить советы!'
TIPS = (
    'Советы по улучшению профиля:\n'
    '— Добавь призыв к действию\n'
    '— Сделай оформление в едином стиле\n'
    '— Добавь отзывы клиентов\n'
    '— Укажи свои преимущества\n'
)
ARTICLE = (
    'Почему карточка не продает?\n'
    '— Нет четкой выгоды для клиента\n'
    '— Слабое визуальное оформление\n'
    '— Нет отзывов и кейсов\n'
    '— Не раскрыта уникальность\n'
)
MORE_INFO = (
    'Полезно знать:\n'
    '— Анализируй конкурентов\n'
    '— Используй сторис для прогрева\n'
    '— Делай регулярные посты с пользой\n'
)
CASE = (
    'Кейс: Клиент увеличил заказы на 40% после аудита профиля и внедрения рекомендаций!'
)
ORDERS = (
    'Как увеличить заказы:\n'
    '— Улучши оформление профиля\n'
    '— Добавь отзывы и кейсы\n'
    '— Используй сторис и посты\n'
    '— Анализируй конкурентов\n'
)
POST = (
    'Пост: Почему важно делать аудит профиля хотя бы раз в 3 месяца?\n'
    '— Меняются тренды\n'
    '— Появляются новые конкуренты\n'
    '— Можно упустить важные детали\n'
)
SYSTEM = (
    'Узнай про систему: Я сравню твой профиль и воронку продаж с конкурентами и дам подробный разбор.\n'
    'Стоимость аудита — всего 500 рублей!'
)
ASK_PHONE = 'Оставь свой номер телефона, чтобы забронировать аудит:'
THANKS = 'Спасибо! Я свяжусь с тобой для проведения аудита.'

# Хендлеры
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Отправляем картинку по ссылке
    await update.message.reply_photo('https://drive.google.com/uc?export=download&id=1XiTdSe_WiKWMyjTt6ZyMRmcxHe3T-DN8')
    # Отправляем новое приветственное сообщение
    welcome_text = (
        '<b>Что умеет бот?</b>\n'
        'Помогает вам выжать максимум из вашей карточки на маркетплейсах – без слива бюджета, хаоса и выгорания.\n'
        '📦 Что внутри:\n'
        '— какие ключевые ошибки совершают 80% селлеров и как их обойти\n'
        '— как в 2025 году удваивают продажи на маркетплейсах — на примерах и кейсах\n'
        '— как не угадывать с фото, а создавать карточку, которая бьёт в боль покупателя и приводит к покупке\n'
        'Концентрат опыта и пользы.'
    )
    await update.message.reply_text(welcome_text, parse_mode='HTML')
    await asyncio.sleep(1)
    keyboard = [[InlineKeyboardButton('Старт', callback_data='start_funnel')]]
    await update.message.reply_text('Нажмите Старт, чтобы продолжить!', reply_markup=InlineKeyboardMarkup(keyboard))

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == 'start_funnel':
        # 1. Отправляем картинку 2.png по ссылке
        await query.message.reply_photo('https://drive.google.com/uc?export=download&id=1GO0wFVkqOT6LeOsSYbZNnK9wzM6T8sCU')
        # 2. Под ней текст
        guide_text = (
            '🎁 Ваш гайд «5 ошибок, из-за которых вы теряете до 90% прибыли на маркетплейсах (и как их исправить)»\n\n'
            '📥 Скачайте гайд, устраните ошибки  и получайте до 5 раз больше заказов с маркетплейсов.'
        )
        keyboard = [[InlineKeyboardButton('Скачать гайд бесплатно', url='https://drive.google.com/file/d/1Bm-tzMCo2l0XPmwSzUwTYgnVw6jEQrMc/view?usp=sharing')]]
        await query.message.reply_text(guide_text, reply_markup=InlineKeyboardMarkup(keyboard))
        return
    if query.data == 'get_tips':
        await query.edit_message_text(TIPS)
        await asyncio.sleep(1)
        await query.message.reply_text(ARTICLE)
        await asyncio.sleep(1)
        await query.message.reply_text(MORE_INFO)
        await asyncio.sleep(1)
        await query.message.reply_text(CASE)
        await asyncio.sleep(1)
        await query.message.reply_text(ORDERS)
        await asyncio.sleep(1)
        await query.message.reply_text(POST)
        keyboard = [[InlineKeyboardButton('Узнать про систему', callback_data='get_system')]]
        await query.message.reply_text('Хочешь узнать про систему аудита?', reply_markup=InlineKeyboardMarkup(keyboard))
    elif query.data == 'get_system':
        await query.edit_message_text(SYSTEM)
        await asyncio.sleep(1)
        await query.message.reply_text(ASK_PHONE)
        context.user_data['awaiting_phone'] = True

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if context.user_data.get('awaiting_phone'):
        phone = update.message.text
        # Здесь можно добавить валидацию номера
        await update.message.reply_text(THANKS)
        context.user_data['awaiting_phone'] = False
    else:
        await update.message.reply_text('Нажмите /start для начала.')


def main():
    print("main() запущен")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CallbackQueryHandler(button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print('Бот запущен!')
    app.run_polling()

if __name__ == '__main__':
    main() 