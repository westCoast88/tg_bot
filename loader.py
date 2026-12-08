from telebot import TeleBot
from telebot.storage import StateMemoryStorage
from config_data import config
import os


# СЮДА ПОДГРУЖАЕМ НУЖНЫЕ ПЕРЕМЕННЫЕ ДЛЯ ИМПОРТА

storage = StateMemoryStorage()

bot = TeleBot(token=config.BOT_TOKEN, state_storage=storage)



