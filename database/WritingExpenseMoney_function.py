from telebot import types
from loader import bot
import datetime
from database.models import ExpenseMoneyWriting


def add_expense_writing_to_db(callback: types.CallbackQuery) -> None:
    """
    Функция создаёт запись о расходе в БД.
    @param callback: объект ответа
    """
    with bot.retrieve_data(callback.from_user.id, callback.message.chat.id) as data:
        ExpenseMoneyWriting.create(
            date=datetime.datetime.now(),
            category=data['category'],
            summ_of_money=data['sum_of_money'],
            comment=data['comment'],
            user_id=callback.from_user.id
        )
