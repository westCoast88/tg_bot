import logging
import os
import random
import time
from typing import List, Union
import matplotlib
import matplotlib.pyplot as plt
import datetime
from keyboards.inline.expense_keyboard import categories_list as expense_categories_list
from keyboards.inline.income_keyboard import categories_list as income_categories_list

matplotlib.use('agg')
functions_plotting_logger = logging.getLogger("functions_plotting_logger")


def save_graph(user_id: int, name: str, stats_period: str) -> str:
    """
    Сохраняет графики в папку пользователя и вовращает путь
    @param user_id: telegram id пользователя
    @param name: наименование графика
    @param stats_period: тип периода ститистики
    @return: путь до изображения
    """
    base_path = f'graphics/{user_id}'
    if not os.path.exists(os.path.join(os.getcwd(), base_path)):
        os.makedirs(base_path)
    file_path = base_path + f'/{str(datetime.datetime.now().date())}_{stats_period}_{name}'
    functions_plotting_logger.debug(f"Попытка сохранить график в {file_path}")
    plt.savefig(file_path,
                transparent=True,
                bbox_inches='tight')
    plt.close()
    functions_plotting_logger.debug(f"график сохранен {os.path.join(os.getcwd(), base_path)} - {os.path.exists(os.path.join(os.getcwd(), base_path))}")
    return file_path


week_days_dict = {
    0: "ПН",
    1: "ВТ",
    2: "СР",
    3: "ЧТ",
    4: "ПТ",
    5: "СБ",
    6: "ВС",
}

settings_for_period = {
    'stats_per_day': {
        'start': 0,
        'total': 24
    },
    'stats_per_week': {
        'start': 1,
        'total': 7
    },
    'stats_per_month': {
        'start': 1,
        'total': 31
    },
    'stats_per_year': {
        'start': 1,
        'total': 12
    }
}
colors = ['#ff6200', '#f0e155', '#1ba214', '#24d8e1', '#9a52ca', '#c987b0', '#5c8af6']
random.shuffle(colors)


def build_pie_graph(graph_data: List[dict],
                    operation_type: str,
                    user_id: int,
                    stats_period: str) -> Union[str, int]:
    """
    Функция строит круговую диаграмму по данным и сохраняет изображение в папке пользователя
    @param graph_data: данные из бд для построения графика
    @param operation_type: тип операции
    @param user_id: telegram id пользователя
    @param stats_period: период статистики
    @return: путь до изображения
    """
    functions_plotting_logger.debug("Пытаемся построить диаграмму")
    values = {}
    categories_list = {}
    if operation_type == 'income_stats_key' or operation_type == 'expense_stats_key':
        if operation_type == 'income_stats_key':
            categories_list = income_categories_list
        elif operation_type == 'expense_stats_key':
            categories_list = expense_categories_list

        functions_plotting_logger.debug("Обрабатываем входные данные")

        for i_data_line in graph_data:
            curr_category = categories_list[i_data_line['category']]
            curr_summ_of_money = i_data_line['summ_of_money']

            if curr_category in values:
                values[curr_category] += curr_summ_of_money
            else:
                values[curr_category] = curr_summ_of_money

        functions_plotting_logger.debug(f"Данные после обработки - {values}")

    if not any(values.values()):
        functions_plotting_logger.debug("Невалидные данные для построения")
        return -1

    def func(pct, alldata) -> str:
        """
        Вернет представление число/процентное содержание от общей
        :param pct: текущее значение в процентах
        :param alldata: массив всех значений
        :return: строковое представление подписи к секции
        """
        absolute = int(pct / 100 * sum(alldata))
        return "{:.1f}%\n({:d})".format(pct, absolute)

    fig, ax = plt.subplots(figsize=(10, 7))
    data = list(values.values())
    ax.pie(data,
           autopct=lambda pct: func(pct, data),
           explode=[0.03 for i in data],
           labels=values,
           shadow=True,
           colors=colors,
           )
    ax.set_title("Детальная статистика")
    path = save_graph(user_id=user_id, name=f'{operation_type}.png', stats_period=stats_period)
    return path
