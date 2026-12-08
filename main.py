from loader import bot
import handlers
from utils.set_bot_commands import set_default_commands
from telebot import custom_filters
import logging.config
from config_data.logging_config import dict_config

logging.config.dictConfig(dict_config)
main = logging.getLogger("main")

bot.add_custom_filter(custom_filters.StateFilter(bot))


if __name__ == "__main__":
    main.info("Бот стартовал")
    set_default_commands(bot)
    bot.infinity_polling()
