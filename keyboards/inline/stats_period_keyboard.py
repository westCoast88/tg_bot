from telebot import types

categories_list = {
    'stats_per_day': 'День',
    'stats_per_week': 'Неделя',
    'stats_per_month': 'Месяц',
    'stats_per_year': 'Год'
}


def add_stats_period_keyboard() -> types.InlineKeyboardMarkup:
    """
    Функция создаст и вернёт inline клавиатуру с периодами статистики.
    @return: объект inline клавиатуры.
    """
    stats_period_keyboard = types.InlineKeyboardMarkup()

    stats_per_day = types.InlineKeyboardButton('День', callback_data='stats_per_day')
    stats_per_week = types.InlineKeyboardButton('Неделя', callback_data='stats_per_week')
    stats_per_month = types.InlineKeyboardButton('Месяц', callback_data='stats_per_month')
    stats_per_year = types.InlineKeyboardButton('Год', callback_data='stats_per_year')

    stats_period_keyboard.row(stats_per_day, stats_per_week, stats_per_month, stats_per_year)

    return stats_period_keyboard
