import os


def clear_saving_data(user_id: int) -> None:
    """
    Форматирует папку с пользовательскими данными когда количество файлов равно/превышает 5
    @param user_id: telegram id пользователя
    """
    target_path = os.path.join(os.getcwd(), f"graphics\{user_id}")
    if not os.path.exists(target_path):
        return
    else:
        files = os.listdir(target_path)
        if len(files) >= 5:
            for i in files:
                os.remove(os.path.join(target_path, i))
