# Инициализация пакета handlers
"""
Пакет с обработчиками команд телеграм-бота блогера

Модули:
- start.py: Обработчик стартового меню и навигации
- proposal.py: Обработка заявок рекламодателей
- info.py: Информация о блогере и статистика каналов
- assistant.py: AI-ассистент на базе Perplexity API
"""

from . import start, proposal, info, assistant

__all__ = ['start', 'proposal', 'info', 'assistant']