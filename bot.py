#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Телеграм-бот для блогера
Основной файл запуска
"""

import asyncio
import logging
import os
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config import Config
from handlers import start, proposal, info, assistant
from utils.database import init_database

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('bot.log'),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger(__name__)

async def main():
    """Главная функция запуска бота"""
    
    # Инициализация конфигурации
    config = Config()
    
    # Создание объектов бота и диспетчера
    bot = Bot(
        token=config.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)
    
    # Инициализация базы данных
    await init_database()
    
    # Регистрация обработчиков
    dp.include_router(start.router)
    dp.include_router(proposal.router)
    dp.include_router(info.router)
    dp.include_router(assistant.router)
    
    # Передача конфигурации в контекст
    dp.workflow_data.update({
        'config': config,
        'bot': bot
    })
    
    logger.info("Бот запущен")
    
    try:
        # Запуск поллинга
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Бот остановлен пользователем")
    except Exception as e:
        logger.error(f"Ошибка при запуске бота: {e}")