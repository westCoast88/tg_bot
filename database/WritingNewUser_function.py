from database.models import User


def add_new_user_to_db(user_id: int, user_name: str) -> None:
    """
    Функция создаёт запись о новом пользователе в БД
    @param user_id: telegram id пользователя
    @param user_name: telegram name пользователя
    """
    User.create(
        telegram_id=user_id,
        telegram_name=user_name
    )
