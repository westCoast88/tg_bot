from telebot.handler_backends import State, StatesGroup


class IncomeState(StatesGroup):
    """
    Состояния класса IncomeState используются в хэндлере fix_income для сохранения данных введенных пользователем о доходе.
    income_category: сохранение информации о выбранной категории дохода
    income_sum_of_money: сохранение информации о полученной сумме денег
    income_add_comment: сохранение комментария к записи пользователя
    income_finish_fix: запись сохраненных данных в бд

    """
    income_category = State()
    income_sum_of_money = State()
    income_add_comment = State()
    income_finish_fix = State()


class ExpenseState(StatesGroup):
    """
    Состояния класса ExpenseState используются в хэндлере fix_expense для сохранения данных введенных пользователем о расходе.
    expense_category: сохранение информации о выбранной категории расхода.
    expense_sum_of_money: сохранение информации о потраченной сумме денег.
    expense_add_comment: сохранение комментария к записи пользователя.
    expense_finish_fix: запись сохраненных данных в бд.
    """
    expense_category = State()
    expense_sum_of_money = State()
    expense_add_comment = State()
    expense_finish_fix = State()


class StatsState(StatesGroup):
    """
    Состояния класса StatsState используются в хэндлере get_stats сохранения данных введенных пользователем о параметрах статистики.
    stats_type: сохранение типа статистики.
    stats_period: сохранение выбранного периода.
    stats_plotting: построение графика.диаграммы на основании выбранных данных.

    stats_get_first_date: сохранение даты начала периода.
    stats_get_second_date: сохранение даты окончания периода.
    stats_choice_operation_type: сохранение типа операции.
    """
    stats_type = State()
    stats_period = State()
    stats_plotting = State()

    stats_get_first_date = State()
    stats_get_second_date = State()
    stats_choice_operation_type = State()

    error_db_state = State()
