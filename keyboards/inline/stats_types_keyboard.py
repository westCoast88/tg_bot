from telebot import types

categories_list = {
    'main_stats_key': 'Общая',
    'expense_stats_key': 'Расходы',
    'income_stats_key': 'Доходы',
    'get_writing_story': 'Получить историю записей'
}


def add_stats_types_keyboard() -> types.InlineKeyboardMarkup:
    """
    Функция создаст и вернёт inline клавиатуру с видами статистики.
    @return: объект inline клавиатуры.
    """
    stats_types_keyboard = types.InlineKeyboardMarkup()

    main_stats_key = types.InlineKeyboardButton('Общая 📊', callback_data='main_stats_key')
    expense_stats_key = types.InlineKeyboardButton('Расходы 📉', callback_data='expense_stats_key')
    income_stats_key = types.InlineKeyboardButton('Доходы 📈', callback_data='income_stats_key')
    get_writing_key = types.InlineKeyboardButton('Получить историю записей 📝', callback_data='get_writing_story')

    stats_types_keyboard.row(main_stats_key, income_stats_key, expense_stats_key)
    stats_types_keyboard.add(get_writing_key)

    return stats_types_keyboard
