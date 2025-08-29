# Инициализация пакета utils
"""
Пакет с утилитами и вспомогательными модулями телеграм-бота блогера

Модули:
- database.py: Работа с данными (CSV файлы, сохранение заявок и переписок)
- email_sender.py: Отправка email уведомлений через SMTP
- perplexity_api.py: Интеграция с Perplexity API для AI-ассистента
"""

from . import database, email_sender, perplexity_api

__all__ = ['database', 'email_sender', 'perplexity_api']