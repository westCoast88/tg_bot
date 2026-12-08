from telebot import types

categories_list = {'products_key': 'Продукты',
                   'utility_bills_key': 'Квартира/Коммуналка',
                   'rest_entertainment_key': 'Развлечения/Отдых',
                   'holiday_key': 'Накопления на отпуск',
                   'credit_key': 'Кредит/ипотека',
                   'health_key': 'Здоровье',
                   'piggy_bank_key': 'Копилка',
                   'other_key': 'Другое'}


def add_expense_keyboard() -> types.InlineKeyboardMarkup:
    """
    Функция создаст и вернёт inline клавиатуру с категориями расхода.
    @return: объект inline клавиатуры.
    """
    expense_keyboard = types.InlineKeyboardMarkup()

    products_key = types.InlineKeyboardButton('Продукты 🍗', callback_data='products_key')
    utility_bills_key = types.InlineKeyboardButton('Квартира/Коммуналка 🏠', callback_data='utility_bills_key')
    rest_entertainment_key = types.InlineKeyboardButton('Развлечения/Отдых 🥂', callback_data='rest_entertainment_key')
    holiday_key = types.InlineKeyboardButton('Накопления на отпуск 🏖', callback_data='holiday_key')
    credit_key = types.InlineKeyboardButton('Кредит/ипотека 💳', callback_data='credit_key')
    health_key = types.InlineKeyboardButton('Здоровье 💊', callback_data='health_key')
    piggy_bank_key = types.InlineKeyboardButton('Копилка 🐖', callback_data='piggy_bank_key')
    other_key = types.InlineKeyboardButton('Другое 🤷‍♂️', callback_data='other_key')

    expense_keyboard.add(products_key)
    expense_keyboard.add(utility_bills_key)
    expense_keyboard.add(rest_entertainment_key)
    expense_keyboard.add(holiday_key)
    expense_keyboard.add(credit_key)
    expense_keyboard.add(health_key)
    expense_keyboard.add(piggy_bank_key)
    expense_keyboard.add(other_key)

    return expense_keyboard
