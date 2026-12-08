import datetime
from typing import Tuple, Union

from peewee import fn
import peewee
from database.models import IncomeMoneyWriting, ExpenseMoneyWriting


def choice_expense_stats_key(stats_period: str, user_id: int) -> peewee.ModelSelect:
    """
    Функция выбирает данные по затратам из таблицы ExpenseMoneyWriting за определенный период
    @param stats_period: выбранный период статистики
    @param user_id: telegram id пользователя
    @return: модель с данными
    """

    now = datetime.datetime.now()
    current_month, current_year, current_day, current_weekday = now.month, now.year, now.day, now.weekday()

    if stats_period == 'stats_per_day':
        query = ExpenseMoneyWriting.select().where(
            ExpenseMoneyWriting.user_id == user_id and fn.DATE(ExpenseMoneyWriting.date) == now.date())
        return query
    elif stats_period == 'stats_per_week':
        delta = datetime.timedelta(days=current_weekday)
        start_day_week = now.date() - delta
        query = ExpenseMoneyWriting.select().where(
            ExpenseMoneyWriting.user_id == user_id and fn.DATE(ExpenseMoneyWriting.date).between(start_day_week, now))
        return query
    elif stats_period == 'stats_per_month':
        first_day_of_current_month = datetime.date(year=current_year, month=current_month, day=1)
        query = ExpenseMoneyWriting.select().where(
            ExpenseMoneyWriting.user_id == user_id and fn.DATE(ExpenseMoneyWriting.date).between(
                first_day_of_current_month,
                now))
        return query
    elif stats_period == 'stats_per_year':
        query = ExpenseMoneyWriting.select().where(
            ExpenseMoneyWriting.user_id == user_id and ExpenseMoneyWriting.date.year == current_year)
        return query


def choice_income_stats_key(stats_period: str, user_id: int) -> peewee.ModelSelect:
    """
    Функция выбирает данные по заработку из таблицы IncomeMoneyWriting за определенный период
    @param stats_period: выбранный период статистики
    @param user_id: telegram id пользователя
    @return: модель с данными
    """

    now = datetime.datetime.now()
    current_month, current_year, current_day, current_weekday = now.month, now.year, now.day, now.weekday()

    if stats_period == 'stats_per_day':
        query = IncomeMoneyWriting.select().where(
            IncomeMoneyWriting.user_id == user_id and fn.DATE(IncomeMoneyWriting.date) == now.date())
        return query
    elif stats_period == 'stats_per_week':
        delta = datetime.timedelta(days=current_weekday)
        start_day_week = now.date() - delta
        query = IncomeMoneyWriting.select().where(
            IncomeMoneyWriting.user_id == user_id and fn.DATE(IncomeMoneyWriting.date).between(start_day_week, now))
        return query
    elif stats_period == 'stats_per_month':
        first_day_of_current_month = datetime.date(year=current_year, month=current_month, day=1)
        query = IncomeMoneyWriting.select().where(
            IncomeMoneyWriting.user_id == user_id and fn.DATE(IncomeMoneyWriting.date).between(
                first_day_of_current_month, now))
        return query
    elif stats_period == 'stats_per_year':
        query = IncomeMoneyWriting.select().where(
            IncomeMoneyWriting.user_id == user_id and IncomeMoneyWriting.date.year == current_year)
        return query


def choice_main_stats_key(stats_period: str, user_id: int) -> Union[Tuple, peewee.ModelSelect]:
    """
    Функция выбирает данные по заработку из таблиц IncomeMoneyWriting, ExpenseMoneyWriting за определенный период
    @param stats_period: выбранный период статистики
    @param user_id: telegram id пользователя
    @return: кортеж моделей с данными
    """
    income_query = choice_income_stats_key(stats_period=stats_period, user_id=user_id)
    expense_query = choice_expense_stats_key(stats_period=stats_period, user_id=user_id)
    return income_query, expense_query


def choice_custom_function(first_date: str, second_date: str, user_id: int, operation_type: str) -> Union[
    Tuple, peewee.ModelSelect]:
    """
    Функция выбирает данные за определенный период, по определенной операции
    @param first_date: начало периода
    @param second_date: окончание периода
    @param user_id: telegram id пользователя
    @param operation_type: тип операции
    @return: модель/кортеж моделей с данными
    """
    if operation_type == 'expense_operation_key':
        query = ExpenseMoneyWriting.select().where(
            ExpenseMoneyWriting.user_id == user_id and fn.DATE(
                ExpenseMoneyWriting.date.between(first_date, second_date)))
        return query
    elif operation_type == 'income_operation_key':
        query = IncomeMoneyWriting.select().where(
            IncomeMoneyWriting.user_id == user_id and fn.DATE(
                IncomeMoneyWriting.date.between(first_date, second_date)))
        return query
    elif operation_type == 'all_operation_key':
        expense_query = ExpenseMoneyWriting.select().where(
            ExpenseMoneyWriting.user_id == user_id and fn.DATE(
                ExpenseMoneyWriting.date.between(first_date, second_date)))

        income_query = IncomeMoneyWriting.select().where(
            IncomeMoneyWriting.user_id == user_id and fn.DATE(
                IncomeMoneyWriting.date.between(first_date, second_date)))
        return expense_query, income_query
