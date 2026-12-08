from telebot import types

categories_list = {'main_work_key': 'Основная работа',
                   'hobby_key': 'Хобби',
                   'other_key': 'Другое'}


def add_income_keyboard() -> types.InlineKeyboardMarkup:
    """
    Функция создаст и вернёт inline клавиатуру с категориями дохода.
    @return: объект inline клавиатуры.
    """
    income_keyboard = types.InlineKeyboardMarkup()

    main_work_key = types.InlineKeyboardButton('Основная работа 💼', callback_data='main_work_key')
    hobby_key = types.InlineKeyboardButton('Хобби 🧶', callback_data='hobby_key')
    other_key = types.InlineKeyboardButton('Другое 🤷‍♂️', callback_data='other_key')

    income_keyboard.add(main_work_key)
    income_keyboard.add(hobby_key)
    income_keyboard.add(other_key)

    return income_keyboard
