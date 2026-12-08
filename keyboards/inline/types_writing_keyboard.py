from telebot import types

operation_type_list = {
    "expense_operation_key": "Расходы",
    "income_operation_key": "Доходы",
    "all_operation_key": "Все записи",
}


def add_operation_type_keyboard() -> types.InlineKeyboardMarkup:
    """
    Функция создаст и вернёт inline клавиатуру с типами статистики.
    @return: объект inline клавиатуры.
    @return:
    """
    operation_type_keyboard = types.InlineKeyboardMarkup()

    expense_button = types.InlineKeyboardButton('Расходы 📉', callback_data='expense_operation_key')
    income_button = types.InlineKeyboardButton('Доходы 📈', callback_data='income_operation_key')
    income_and_expense_button = types.InlineKeyboardButton('Все записи 📊',
                                                           callback_data='all_operation_key')

    operation_type_keyboard.row(expense_button, income_button, income_and_expense_button)
    return operation_type_keyboard
