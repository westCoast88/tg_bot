import peewee

db = peewee.SqliteDatabase('database/money_writing.db')


class BaseModel(peewee.Model):
    class Meta():
        database = db
        id = peewee.IntegerField(primary_key=True)


class User(BaseModel):
    """
    Модель описывает пользователя.
    id: id записи в таблице
    telegram_id: telegram id пользователя
    telegram_name: никнейм пользователя
    """
    telegram_id = peewee.IntegerField()
    telegram_name = peewee.CharField()


class ExpenseMoneyWriting(BaseModel):
    """
    Модель описвыает запись об операции расхода.
    id: id записи в таблице
    user_id: ссылка на telegram id пользователя
    date: дата-время создания записи
    category: категория расхода
    summ_of_money: сумма денег
    comment: комментарий
    """
    user_id = peewee.ForeignKeyField(User, backref='ExpenseMoneyWriting', to_field='telegram_id')
    date = peewee.DateTimeField()
    category = peewee.CharField()
    summ_of_money = peewee.IntegerField()
    comment = peewee.CharField()


class IncomeMoneyWriting(BaseModel):
    """
    Модель описвыает запись об операции дохода.
    id: id записи в таблице
    user_id: ссылка на telegram id пользователя
    date: дата-время создания записи
    category: категория дохода
    summ_of_money: сумма денег
    comment: комментарий
    """
    user_id = peewee.ForeignKeyField(User, backref='IncomeMoneyWriting', to_field='telegram_id')
    date = peewee.DateTimeField()
    category = peewee.CharField()
    summ_of_money = peewee.IntegerField()
    comment = peewee.CharField()


db.create_tables([User, ExpenseMoneyWriting, IncomeMoneyWriting])


