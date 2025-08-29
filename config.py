#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Конфигурация бота
"""

import os
from dataclasses import dataclass
from typing import Optional

@dataclass
class Config:
    """Класс конфигурации бота"""
    
    # Токен Telegram бота
    BOT_TOKEN: str
    
    # Perplexity API
    PERPLEXITY_API_KEY: str
    
    # Настройки блогера
    BLOGGER_NAME: str
    BLOGGER_BIO: str
    BLOGGER_PHOTO_PATH: str
    WELCOME_BANNER_PATH: str
    
    # Email настройки
    SMTP_SERVER: str
    SMTP_PORT: int
    EMAIL_USER: str
    EMAIL_PASSWORD: str
    ADMIN_EMAIL: str
    
    # Google Sheets (опционально)
    GOOGLE_SHEETS_CREDENTIALS: Optional[str]
    SPREADSHEET_ID: Optional[str]
    
    # Telegram админа для уведомлений
    ADMIN_CHAT_ID: Optional[int]
    
    # Пути к файлам
    STATISTICS_FOLDER: str
    DATA_FOLDER: str
    
    def __init__(self):
        """Инициализация конфигурации из переменных окружения"""
        
        # Обязательные параметры
        self.BOT_TOKEN = os.getenv('BOT_TOKEN', '')
        self.PERPLEXITY_API_KEY = os.getenv('PERPLEXITY_API_KEY', '')
        
        # Информация о блогере
        self.BLOGGER_NAME = os.getenv('BLOGGER_NAME', 'Блогер')
        self.BLOGGER_BIO = os.getenv('BLOGGER_BIO', 
            'Опытный блогер с многолетним стажем. '
            'Создаю качественный контент для своей аудитории.')
        self.BLOGGER_PHOTO_PATH = os.getenv('BLOGGER_PHOTO_PATH', 
            'static/images/blogger_photo.jpg')
        self.WELCOME_BANNER_PATH = os.getenv('WELCOME_BANNER_PATH', 
            'static/images/welcome_banner.jpg')
        
        # Email настройки
        self.SMTP_SERVER = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
        self.SMTP_PORT = int(os.getenv('SMTP_PORT', '587'))
        self.EMAIL_USER = os.getenv('EMAIL_USER', '')
        self.EMAIL_PASSWORD = os.getenv('EMAIL_PASSWORD', '')
        self.ADMIN_EMAIL = os.getenv('ADMIN_EMAIL', '')
        
        # Опциональные параметры
        self.GOOGLE_SHEETS_CREDENTIALS = os.getenv('GOOGLE_SHEETS_CREDENTIALS')
        self.SPREADSHEET_ID = os.getenv('SPREADSHEET_ID')
        
        admin_chat_id = os.getenv('ADMIN_CHAT_ID')
        self.ADMIN_CHAT_ID = int(admin_chat_id) if admin_chat_id else None
        
        # Пути к папкам
        self.STATISTICS_FOLDER = os.getenv('STATISTICS_FOLDER', 'static/statistics')
        self.DATA_FOLDER = os.getenv('DATA_FOLDER', 'data')
        
        # Создание необходимых папок
        self._create_directories()
        
        # Проверка обязательных параметров
        self._validate_config()
    
    def _create_directories(self):
        """Создание необходимых директорий"""
        directories = [
            'static/images',
            'static/statistics',
            'data',
            'logs'
        ]
        
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
    
    def _validate_config(self):
        """Проверка обязательных параметров конфигурации"""
        required_params = [
            ('BOT_TOKEN', self.BOT_TOKEN),
            ('PERPLEXITY_API_KEY', self.PERPLEXITY_API_KEY),
        ]
        
        missing_params = []
        for param_name, param_value in required_params:
            if not param_value:
                missing_params.append(param_name)
        
        if missing_params:
            raise ValueError(
                f"Отсутствуют обязательные параметры конфигурации: "
                f"{', '.join(missing_params)}"
            )

# Информация о блогере для ассистента
BLOGGER_PROFILE = {
    "name": "Блогер",
    "description": "Опытный блогер и контент-мейкер",
    "channels": [
        {
            "name": "Основной канал",
            "subscribers": "50K+",
            "engagement": "5-7%",
            "type": "Образовательный контент"
        }
    ],
    "collaboration_examples": [
        "Интеграция с IT-продуктами",
        "Обзоры образовательных курсов", 
        "Реклама бизнес-инструментов"
    ],
    "rates": {
        "post": "от 30,000 руб",
        "story": "от 15,000 руб",
        "video": "от 50,000 руб"
    },
    "contact": "@blogger_username"
}