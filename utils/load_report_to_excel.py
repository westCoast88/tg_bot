from typing import Dict
import pandas as pd
import os
import datetime


def load_report_to_excel(data: Dict, user_id: int, operation_type: str) -> str:
    """
    Записывает данные в эксель-файл и возвращает путь до этого файла
    @param data: данные из дб
    @param user_id: telegram id пользователя
    @param operation_type: тип операции по которому были выбраны данныеы
    @return: путь до созданного файла
    """
    data = pd.DataFrame(data)
    base_path = f'graphics/{user_id}'
    if not os.path.exists(os.path.join(os.getcwd(), base_path)):
        os.mkdir(base_path)
    file_path = base_path + f'/{str(datetime.datetime.now().date())}_{operation_type}.xlsx'
    pd.set_option('max_colwidth', 120)
    data.to_excel(file_path)
    return file_path
