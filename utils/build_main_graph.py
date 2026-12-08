import logging
from typing import List, Tuple
import matplotlib
import matplotlib.pyplot as plt
from utils.build_pie_graph import settings_for_period, save_graph

matplotlib.use('agg')
functions_plotting_logger = logging.getLogger("functions_plotting_logger")

def replace_absent_value_by_zero(time_stamp, values, stats_period) -> Tuple:
    """
    Делит временной отрезок на равные промежутки.
    Если значение суммы для определенной метки не указано, то ему присваивается значение 0.
    @param time_stamp: временные метки зписей операций
    @param values: суммы операция
    @param stats_period: тип периода статистики
    @return: обновленный массив временных меток, обновленный массив с суммами операций
    """
    res = []
    if stats_period == 'stats_per_day':
        time_stamp = [round(i) for i in time_stamp]

    merged_data = [(time_stamp[i], values[i]) for i in range(len(time_stamp))]

    for i_index in range(settings_for_period[stats_period]['total']):
        if i_index in time_stamp:
            slice = list(filter(lambda x: x[0] == i_index, merged_data))
            res.extend(slice)
        else:
            res.append((i_index, 0))

    res.sort()
    update_time_stamp = list(map(lambda x: x[0], res))
    update_values = list(map(lambda x: x[1], res))
    return update_time_stamp, update_values


def structure_data_for_main_graph(data: List[dict], stats_period: str) -> Tuple:
    """
    Обработка данных для построения основного графика
    @param data: данные для построения
    @param stats_period: тип периода статистики
    @return: массив временных меток операций, массив с суммами операций
    """
    time_stamps = []
    values = []

    for i_line in data:
        if stats_period == 'stats_per_day':
            time = f'{i_line["date"].time().hour}.{i_line["date"].time().minute}'
            time_stamps.append(float(time))
            values.append(i_line["summ_of_money"])
        elif stats_period == 'stats_per_month':
            time_stamps.append(i_line["date"].date().day)
            values.append(i_line["summ_of_money"])
        elif stats_period == 'stats_per_year':
            time_stamps.append(i_line["date"].date().month)
            values.append(i_line["summ_of_money"])
        else:
            time_stamps.append(i_line["date"].date())
            values.append(i_line["summ_of_money"])

    if stats_period == 'stats_per_day':
        update_time_stamp, update_values = replace_absent_value_by_zero(time_stamps, values, stats_period)
    elif stats_period == 'stats_per_week':
        time_stamps = [i.weekday() for i in time_stamps]  # меняем дату на порядковый номер дня недели
        update_time_stamp, update_values = replace_absent_value_by_zero(time_stamps, values, stats_period)
    elif stats_period == 'stats_per_month':
        update_time_stamp, update_values = replace_absent_value_by_zero(time_stamps, values, stats_period)
    elif stats_period == 'stats_per_year':
        update_time_stamp, update_values = replace_absent_value_by_zero(time_stamps, values, stats_period)
    return update_time_stamp, update_values


def build_main_graph(graph_data: List[List[dict]], user_id: int, operation_type: str, stats_period: str) -> str:
    """
    Строит линейный график и возвращает путь до него
    @param graph_data: данные из бд
    @param user_id: telegram id пользователя
    @param operation_type: тип операции
    @param stats_period: тип периода статистики
    @return: путь до графика
    """
    functions_plotting_logger.debug("Пытаемся построить общий график")
    functions_plotting_logger.debug("Обрабатываем данные для построения")
    functions_plotting_logger.debug("Выбираем необходимые данные")
    income_time_stamps, income_values = structure_data_for_main_graph(graph_data[0], stats_period=stats_period)
    expense_time_stamps, expense_values = structure_data_for_main_graph(graph_data[1], stats_period=stats_period)

    plt.xlim(settings_for_period[stats_period]['start'], settings_for_period[stats_period]['total'])
    plt.xticks(ticks=expense_time_stamps, rotation=0)

    plt.grid(axis='x')
    plt.plot(income_time_stamps, income_values,
             color='#d01b41',
             alpha=0.7,
             marker='o',
             markersize=5,
             linewidth=2,
             label='Expense')

    plt.plot(expense_time_stamps, expense_values,
             color='green',
             alpha=0.7,
             marker='o',
             markersize=5,
             linewidth=4,
             label='Income')

    path = save_graph(user_id=user_id, name=f'{operation_type}.png', stats_period=stats_period)
    return path
