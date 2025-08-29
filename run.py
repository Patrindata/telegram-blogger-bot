#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Скрипт для запуска бота в production режиме
"""

import os
import sys
import subprocess
import logging
from pathlib import Path

def setup_logging():
    """Настройка логирования"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler('startup.log'),
            logging.StreamHandler()
        ]
    )

def check_env_file():
    """Проверка наличия файла .env"""
    if not os.path.exists('.env'):
        logging.error("Файл .env не найден!")
        logging.info("Скопируйте .env.example в .env и заполните настройки")
        return False
    return True

def check_directories():
    """Создание необходимых директорий"""
    directories = [
        'static/images',
        'static/statistics', 
        'data',
        'logs',
        'handlers',
        'utils'
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        logging.info(f"Создана директория: {directory}")

def install_dependencies():
    """Установка зависимостей"""
    try:
        logging.info("Установка зависимостей...")
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'])
        logging.info("Зависимости установлены успешно")
        return True
    except subprocess.CalledProcessError as e:
        logging.error(f"Ошибка установки зависимостей: {e}")
        return False

def main():
    """Главная функция запуска"""
    setup_logging()
    
    logging.info("=== Запуск телеграм-бота блогера ===")
    
    # Проверки
    if not check_env_file():
        return 1
    
    check_directories()
    
    # Установка зависимостей (опционально)
    install_deps = input("Установить зависимости? (y/n): ").lower().strip()
    if install_deps == 'y':
        if not install_dependencies():
            return 1
    
    # Запуск бота
    try:
        logging.info("Запуск бота...")
        subprocess.run([sys.executable, 'bot.py'])
    except KeyboardInterrupt:
        logging.info("Бот остановлен пользователем")
    except Exception as e:
        logging.error(f"Ошибка запуска бота: {e}")
        return 1
    
    return 0

if __name__ == '__main__':
    exit(main())