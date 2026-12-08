from telebot.types import Message
from loader import bot
from database.WritingNewUser_function import add_new_user_to_db
from database.models import User


@bot.message_handler(commands=["start"])
def bot_start(message: Message) -> None:
    """
    Приветствие и регистрация пользователя.
    @param message: объект telegram message
    """
    bot.send_message(message.chat.id, f"Привет, {message.from_user.full_name}!")
    bot.send_message(message.chat.id, f"Я помогу тебе следить за твоими деньгами.\n"
                                      f"Вноси сюда информацию о своих расходах и доходах, а я прослежу чтобы ничего не упустить.\n"
                                      f"Получить справку по командам можно тут {'/help'}")
    if User.get_or_none(User.telegram_id == message.from_user.id) is None:
        add_new_user_to_db(user_id=message.from_user.id, user_name=message.from_user.full_name)
