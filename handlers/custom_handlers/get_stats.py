import os
from typing import List, Dict
from telebot import types
from database.choice_data_from_db import choice_expense_stats_key, choice_income_stats_key, choice_main_stats_key, \
    choice_custom_function
from keyboards.inline.stats_period_keyboard import add_stats_period_keyboard
from keyboards.inline.stats_types_keyboard import add_stats_types_keyboard
from loader import bot
from states.states import StatsState
from utils.build_pie_graph import build_pie_graph
from utils.build_main_graph import build_main_graph
from keyboards.inline.stats_types_keyboard import categories_list as stats_types_categories_list
from keyboards.inline.stats_period_keyboard import categories_list as stats_period_categories_list
from keyboards.inline.types_writing_keyboard import add_operation_type_keyboard, operation_type_list
from database.models import User
from utils.load_report_to_excel import load_report_to_excel
from keyboards.inline.expense_keyboard import categories_list as expense_categories_list
from keyboards.inline.income_keyboard import categories_list as income_categories_list
import logging

stats_handler_logger = logging.getLogger("stats_handler_logger")

common_categories = {}
common_categories.update(expense_categories_list)
common_categories.update(income_categories_list)


def structure_my_data(data_from_base) -> List[dict]:
    """
    Представляет данные в виде списка словарей
    @param data_from_base: данные из базы данных
    @return: спимок объектов
    """

    data_list = []
    for i_line in data_from_base:
        data_list.append({
            'id': i_line.id,
            'date': i_line.date,
            'category': i_line.category,
            'summ_of_money': i_line.summ_of_money,
            'comment': i_line.summ_of_money
        })
    return data_list


def structure_data_for_excel(data_from_db: List[dict]) -> Dict:
    """
    Группирует данные для использования frame
    @param data_from_db: данные из базы данных
    @return: словарь со списками свойств
    """
    stats_handler_logger.debug("Попытка перегруппировки данных в словарь")
    result_dict = {
        'date': [],
        'time': [],
        'category': [],
        'summs': [],
        'comments': [],
    }

    if isinstance(data_from_db, tuple):
        for i in range(len(data_from_db)):
            for i_elem in data_from_db[i]:
                result_dict['date'].append(i_elem.date.date())
                result_dict['time'].append(i_elem.date.time())
                result_dict['category'].append(common_categories[i_elem.category])
                result_dict['summs'].append(i_elem.summ_of_money)
                result_dict['comments'].append(i_elem.comment)
    else:
        for i_elem in data_from_db:
            result_dict['date'].append(i_elem.date.date())
            result_dict['time'].append(i_elem.date.time())
            result_dict['category'].append(common_categories[i_elem.category])
            result_dict['summs'].append(i_elem.summ_of_money)
            result_dict['comments'].append(i_elem.comment)
    return result_dict


@bot.message_handler(commands=["get_stats"])
def get_stats(message: types.Message) -> None:
    """
    Проверка регистрации пользователя. Выбор типа статистики.
    @param message: объект telegram message
    """
    stats_handler_logger.debug("Попытка выбора категории затрат")
    if User.get_or_none(User.telegram_id == message.from_user.id) is None:
        stats_handler_logger.debug("Попытка не удалась, пользователь не зарегистрирован")
        bot.reply_to(message, "Вы не зарегистрированы. Напишите /start")
        return
    keyboard = add_stats_types_keyboard()
    bot.send_message(message.from_user.id, text='Пожалуйста выбери *тип* статистики', reply_markup=keyboard,
                     parse_mode='MarkdownV2')
    bot.set_state(message.from_user.id, StatsState.stats_type, message.chat.id)


@bot.callback_query_handler(func=lambda callback: True, state=StatsState.stats_type)
def choice_stats_type(callback: types.CallbackQuery) -> None:
    """
    Запись типа статистики. Выбор периода статистики.
    Сценарий 1: Выбран тип статистики ИСТОРИЯ ЗАПИСЕЙ - запрос даты начала периода
    Сценарий 2: Выбран тип статистики общая/доходы/расходы - выбор периода статистики
    @param callback: объект ответа
    """
    with bot.retrieve_data(callback.from_user.id, callback.message.chat.id) as data:
        data['stats_type'] = callback.data
        stats_handler_logger.debug(f"Выбранный тип - {data['stats_type']}")

    if data['stats_type'] == 'get_writing_story':
        bot.send_message(callback.from_user.id,
                         text="За какой период необходимо выбрать записи? \nВведите дату __начала__ периода в формате ДД\.ММ\.ГГГ",
                         parse_mode='MarkdownV2')
        stats_handler_logger.debug("Запрос даты начала периода")
        bot.set_state(callback.from_user.id, StatsState.stats_get_first_date, callback.message.chat.id)
    else:
        keyboard = add_stats_period_keyboard()
        bot.send_message(callback.from_user.id, text="Пожалуйста выбери период", reply_markup=keyboard)
        stats_handler_logger.debug("Выбор периода")
        bot.set_state(callback.from_user.id, StatsState.stats_period, callback.message.chat.id)


@bot.message_handler(func=lambda callback: True, state=StatsState.stats_get_first_date,
                     regexp=r'0?([1-9]|[1-2]{1}[0-9]?|3[0-1])\.0?([1-9]{1}|1[0-2])\.(202[3-5])')
def get_first_date(message: types.Message) -> None:
    """
    Запись начала периода. Запрос даты окончания периода.
    @param message: объект telegram message
    """
    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['first_date'] = message.text
        stats_handler_logger.debug(f"Выбранная дата начала периода - {data['first_date']}")
    bot.send_message(message.chat.id, text="Введите дату __окончания__ периода в формате ДД\.ММ\.ГГГ",
                     parse_mode='MarkdownV2')
    stats_handler_logger.debug("Запрос даты окончания периода")
    bot.set_state(message.from_user.id, StatsState.stats_get_second_date, message.chat.id)


@bot.message_handler(state=StatsState.stats_get_first_date)
def check_first_input_date(message: types.Message) -> None:
    """
    Валидация даты начала периода.
    @param message: объект telegram message
    """
    stats_handler_logger.debug(f"Была введена некорректная дата - {message.text}")
    bot.send_message(message.chat.id, text="Введите корректную дату в формате ДД.ММ.ГГГ")


@bot.message_handler(func=lambda callback: True, state=StatsState.stats_get_second_date,
                     regexp=r'0?([1-9]|[1-2]{1}[0-9]?|3[0-1])\.0?([1-9]{1}|1[0-2])\.(202[3-5])')
def get_second_date(message: types.Message) -> None:
    """
    Запись даты окончания периода. Выбор типа операций.
    @param message: объект telegram message
    """
    with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
        data['second_date'] = message.text
        stats_handler_logger.debug(f"Выбранная дата окончания периода - {data['second_date']}")
    keyboard = add_operation_type_keyboard()
    stats_handler_logger.debug("Запрос типа операции")
    bot.send_message(message.chat.id, "По какому типу орперации выбрать записи?", reply_markup=keyboard)
    bot.set_state(message.from_user.id, StatsState.stats_choice_operation_type, message.chat.id)


@bot.message_handler(state=StatsState.stats_get_second_date)
def check_first_input_date(message: types.Message) -> None:
    """
    Валидация окончания начала периода.
    @param message: объект telegram message
    """
    stats_handler_logger.debug(f"Была введена некорректная дата - {message.text}")
    bot.send_message(message.chat.id, text="Введите корректную дату в формате ДД.ММ.ГГГ")


@bot.callback_query_handler(func=lambda callback: True, state=StatsState.stats_choice_operation_type)
def choice_operation_type(callback: types.CallbackQuery) -> None:
    """
    Запись типа операций. Запрос к бд по выбранным параметрам.
    Формирование и отправка файла с детализацией.
    @param callback: объект ответа
    """
    with bot.retrieve_data(callback.from_user.id, callback.message.chat.id) as data:
        data['operation_type'] = callback.data
        stats_handler_logger.debug(f"Выбранный тип операции - {data['operation_type']}")
        bot.send_message(callback.from_user.id,
                         text=f'Выбранный период: {data["first_date"]} - {data["second_date"]} \nТип операций: {operation_type_list[data["operation_type"]]}')
    try:
        stats_handler_logger.debug("Попытка запроса к бд по указанным параметрам")
        data_from_db = choice_custom_function(first_date=data["first_date"], second_date=data["second_date"],
                                              operation_type=data["operation_type"], user_id=callback.from_user.id)
    except Exception:
        stats_handler_logger.warning(f"При попытке извлечения данных произошла ошибка.")
        bot.send_message(callback.from_user.id,
                         text="При попытке извлечения данных произошла ошибка.\nПроверьте корректность введенныхданных и попытайтесь ещё.")
        bot.delete_state(callback.from_user.id, callback.message.chat.id)
        return
    else:
        if data["operation_type"] == "all_operation_key":
            stats_handler_logger.debug(
                f"Данные по запросу из базы: \n {[(i_el.date, i_el.category, i_el.summ_of_money, i_el.comment) for query in data_from_db for i_el in query]}")
        else:
            stats_handler_logger.debug(
                f"Данные по запросу из базы:\n \t{[(i_el.date, i_el.category, i_el.summ_of_money, i_el.comment) for i_el in data_from_db]}")


        data = structure_data_for_excel(data_from_db=data_from_db)
        doc_path = load_report_to_excel(data, user_id=callback.from_user.id, operation_type=callback.data)
        stats_handler_logger.debug(f"Создание и сохранение файла с детализацией {doc_path}")
        with open(doc_path, 'rb') as file:
            stats_handler_logger.debug(f"Отправка файла пользователю {callback.from_user.id}")
            bot.send_document(callback.message.chat.id, file)
        stats_handler_logger.debug(f"Удаление файла {doc_path}")
        os.remove(doc_path)
        bot.delete_state(callback.from_user.id, callback.message.chat.id)


@bot.callback_query_handler(
    func=lambda callback: True,
    state=StatsState.stats_period)
def choice_stats_period(callback: types.CallbackQuery) -> None:
    """
    Построение графика на основе выбранных данных и отправка в чат с описанием
    @param callback: объект ответа
    """
    user_id = callback.from_user.id
    with bot.retrieve_data(callback.from_user.id, callback.message.chat.id) as data:
        data['stats_period'] = callback.data
        stats_handler_logger.debug(f"Выбранный период - {data['stats_period']}")
    try:
        stats_handler_logger.debug("Попытка запроса к бд по указанным параметрам")
        if data['stats_type'] == 'expense_stats_key':
            data_from_base = choice_expense_stats_key(stats_period=data['stats_period'], user_id=user_id)
        elif data['stats_type'] == 'income_stats_key':
            data_from_base = choice_income_stats_key(stats_period=data['stats_period'], user_id=user_id)
        elif data['stats_type'] == 'main_stats_key':
            data_from_base = choice_main_stats_key(stats_period=data['stats_period'], user_id=user_id)
    except Exception:
        bot.send_message(callback.from_user.id,
                         text="При попытке извлечения данных произошла ошибка.\nПроверьте корректность введенныхданных и попытайтесь ещё.")
        stats_handler_logger.debug("При попытке извлечения данных произошла ошибка.")
        bot.delete_state(callback.from_user.id, callback.message.chat.id)
        return
    else:
        data_list = []
        if data['stats_type'] == 'expense_stats_key' or data['stats_type'] == 'income_stats_key':
            stats_handler_logger.debug(
                f"Данные по запросу из базы: \n \t{[(i_el.date, i_el.date, i_el.category, i_el.summ_of_money, i_el.comment) for i_el in data_from_base]}")
            stats_handler_logger.debug("Попытка перегруппировки данных")
            data_list = structure_my_data(data_from_base)
        elif data['stats_type'] == 'main_stats_key':
            stats_handler_logger.debug(
                f"Данные по запросу из базы: \n \t{[(i_el.date, i_el.category, i_el.summ_of_money, i_el.comment) for query in data_from_base for i_el in query]}]")
            stats_handler_logger.debug("Попытка перегруппировки данных")
            for i in data_from_base:
                data_from_one_table = structure_my_data(i)
                data_list.append(data_from_one_table)

        stats_handler_logger.debug("Попытка построения графика")
        if data['stats_type'] == 'expense_stats_key' or data['stats_type'] == 'income_stats_key':
            graph_path = build_pie_graph(graph_data=data_list, operation_type=data['stats_type'], user_id=user_id,
                                         stats_period=data['stats_period'])
        else:
            graph_path = build_main_graph(data_list, user_id=user_id, operation_type=data['stats_type'],
                                          stats_period=data['stats_period'])

        data_not_found = False
        if graph_path == -1:
            data_not_found = True
            graph_path = os.path.join(os.getcwd(), os.path.relpath('common/basic_answer/data_not_found.png'))

        stats_handler_logger.debug(f"Построенный график находится в {graph_path}")
        bot.set_state(callback.from_user.id, StatsState.stats_plotting, callback.message.chat.id)
        stats_handler_logger.debug(f"Отправка графика пользователю {callback.from_user.id}")
        with open(graph_path, 'rb') as photo_file:
            bot.send_photo(callback.message.chat.id,
                           photo=photo_file,
                           caption=f"Результат построения графика *{stats_types_categories_list[data['stats_type']]}*"
                                   f" период : *{stats_period_categories_list[data['stats_period']]}*",
                           parse_mode='MarkdownV2')
        if not data_not_found:
            stats_handler_logger.debug(f"Удаление графика {graph_path}")
            os.remove(graph_path)
        bot.delete_state(callback.from_user.id, callback.message.chat.id)
