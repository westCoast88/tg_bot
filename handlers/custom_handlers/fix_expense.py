import logging

from telebot import types
from keyboards.inline.expense_keyboard import add_expense_keyboard, categories_list
from keyboards.inline.yes_no_comment import add_yes_or_no_keyboard
from loader import bot
from states.states import ExpenseState
from database.WritingExpenseMoney_function import add_expense_writing_to_db
from database.models import User

fix_writing_logger = logging.getLogger("fix_writing_logger")

@bot.message_handler(commands=["fix_expense"])
def fix_expense(message: types.Message) -> None:
    """
    Проверка регистрации пользователя и выбор категории затрат.
    @param message: объект telegram message
    """
    fix_writing_logger.debug("Попытка выбора категории затрат")
    if User.get_or_none(User.telegram_id == message.from_user.id) is None:
        bot.reply_to(message, "Вы не зарегистрированы. Напишите /start")
        fix_writing_logger.debug("Попытка не удалась, пользователь не зарегистрирован")
        return
    keyboard = add_expense_keyboard()
    bot.send_message(message.from_user.id, text='Пожалуйста, веберите *категорию* из списка',
                     parse_mode='MarkdownV2',
                     reply_markup=keyboard)
    bot.set_state(message.from_user.id, ExpenseState.expense_category, message.chat.id)


@bot.callback_query_handler(func=lambda callback: True, state=ExpenseState.expense_category)
def how_many(callback: types.CallbackQuery) -> None:
    """
    Сохранение категории затрат. Ввод суммы затраты.
    @param callback: объект ответа
    """
    bot.set_state(callback.from_user.id, ExpenseState.expense_sum_of_money, callback.message.chat.id)
    with bot.retrieve_data(callback.from_user.id, callback.message.chat.id) as data:
        data['comment'] = ''
        data['category'] = callback.data
        fix_writing_logger.debug(f"Выбранная категория - {data['category']}")
    bot.send_message(callback.from_user.id, text='Пожалуйста, введите *сумму* цифрами', parse_mode='MarkdownV2')


@bot.message_handler(state=ExpenseState.expense_sum_of_money, regexp='[0-9]+')
def fix_expense(message: types.Message) -> None:
    """
    Сохранение суммы затрат. Запрос на добавление комментария.
    @param message: объект telegram message
    """
    keyboard = add_yes_or_no_keyboard()
    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['sum_of_money'] = message.text
        fix_writing_logger.debug(f"Введенная сумма - {data['sum_of_money']}")
    bot.send_message(message.from_user.id, text='Хотите добавить комментарий к записи?', reply_markup=keyboard)
    bot.set_state(message.from_user.id, ExpenseState.expense_add_comment, message.chat.id)


@bot.message_handler(state=ExpenseState.expense_sum_of_money)
def input_processing(message: types.Message) -> None:
    """
    Валидация ввода суммы.
    @param message: объект telegram message
    """
    fix_writing_logger.debug(f"Введена некорректная сумма - {message.text}")
    bot.send_message(message.from_user.id, text="Введите целое чило цифрами!")


@bot.callback_query_handler(func=lambda callback: callback.data == 'yes', state=ExpenseState.expense_add_comment)
def add_comment(callback: types.CallbackQuery) -> None:
    """
    Сценарий 1: пользователь будет вводить комментарий.
    Ввод комментария.
    @param callback:объект ответа
    """
    bot.send_message(callback.from_user.id, text='Пожалуйста введите ваш комментарий')


@bot.message_handler(state=ExpenseState.expense_add_comment)
def save_comment(message: types.Message) -> None:
    """
    Сценарий 1: пользователь будет вводить комментарий.
    Сохранение комментария. Вывод записанных данных и запрос на сохранение записи.
    @param message: объект telegram message
    """
    keyboard = add_yes_or_no_keyboard()
    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['comment'] = message.text
        fix_writing_logger.debug(f"Введенный комментарий - {data['comment']}")
        bot.send_message(message.from_user.id,
                         text=f"Вы выбрали: *{categories_list[data['category']]} : {data['sum_of_money']} : {data['comment']}*",
                         parse_mode='MarkdownV2', )
        fix_writing_logger.debug("Запрос на запись введенных данных")
        bot.send_message(message.from_user.id, text='Хотите внести запись?', reply_markup=keyboard)
    bot.set_state(message.from_user.id, ExpenseState.expense_finish_fix, message.chat.id)


@bot.callback_query_handler(func=lambda callback: callback.data == 'no', state=ExpenseState.expense_add_comment)
def continue_without_comment(callback: types.CallbackQuery) -> None:
    """
    Сценарий 2: пользователь не будет вводить комментарий.
    Вывод записанных данных и запрос на сохранение записи.
    @param callback: объект ответа
    """
    keyboard = add_yes_or_no_keyboard()
    bot.set_state(callback.from_user.id, ExpenseState.expense_finish_fix, callback.message.chat.id)
    with bot.retrieve_data(callback.from_user.id, callback.message.chat.id) as data:
        bot.send_message(callback.from_user.id,
                         text=f"Вы выбрали: *{categories_list[data['category']]} : {data['sum_of_money']}*",
                         parse_mode='MarkdownV2', )
        fix_writing_logger.debug("Запрос на запись введенных данных")
        bot.send_message(callback.from_user.id, text='Хотите внести запись?', reply_markup=keyboard)


@bot.callback_query_handler(func=lambda callback: callback.data == 'yes', state=ExpenseState.expense_finish_fix)
def finish(callback: types.CallbackQuery) -> None:
    """
    Сценарий 3: пользователь подтверждает желание сохранить данные.
    Запись данных в базу данных и уведомление пользователя.
    @param callback: объект ответа
    """
    try:
        fix_writing_logger.debug("Попытка записи данных в бд")
        add_expense_writing_to_db(callback)
    except Exception:
        fix_writing_logger.warning("При попытке записи данных произошла ошибка")
        bot.send_message(callback.from_user.id, text=f"При попытке записи данных произошла ошибка")
    else:
        fix_writing_logger.warning("Данные записаны успешно")
        bot.send_message(callback.from_user.id, text=f"Записано!")
    finally:
        bot.delete_state(callback.from_user.id, callback.message.chat.id)


@bot.callback_query_handler(func=lambda callback: callback.data == 'no', state=ExpenseState.expense_finish_fix)
def cancel(callback: types.CallbackQuery) -> None:
    """
    Сценарий 4: пользователь вне хочет сохранять данные.
    Уведомление об отмене записи.
    @param callback: объект ответа
    """
    bot.send_message(callback.from_user.id, text=f"Запись отменена")
    fix_writing_logger.debug("Пользователь отменил запись данных")
    bot.delete_state(callback.from_user.id, callback.message.chat.id)
