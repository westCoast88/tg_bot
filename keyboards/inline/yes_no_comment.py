from telebot import types


def add_yes_or_no_keyboard() -> types.InlineKeyboardMarkup:
    """
    Функция создаст и вернёт inline клавиатуру с вариантами ответа ДА/НЕТ.
    @return: объект inline клавиатуры.
    """
    yes_or_no_keyboard = types.InlineKeyboardMarkup()

    products_key = types.InlineKeyboardButton('Да ✅', callback_data='yes')
    utility_bills_key = types.InlineKeyboardButton('Нет ❌', callback_data='no')

    yes_or_no_keyboard.row(products_key, utility_bills_key)

    return yes_or_no_keyboard
