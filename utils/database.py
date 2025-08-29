#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Работа с базой данных и файлами
"""

import csv
import os
import aiofiles
import logging
from datetime import datetime
from typing import Dict, Any

logger = logging.getLogger(__name__)

async def init_database():
    """Инициализация файлов базы данных"""
    
    # Создаем папки если их нет
    os.makedirs('data', exist_ok=True)
    
    # Файл с заявками
    proposals_file = 'data/proposals.csv'  
    if not os.path.exists(proposals_file):
        async with aiofiles.open(proposals_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(await f.__aenter__())
            await writer.writerow([
                'timestamp', 'user_id', 'username', 'full_name', 'proposal'
            ])
    
    # Файл с переписками ассистента
    conversations_file = 'data/conversations.csv'
    if not os.path.exists(conversations_file):
        async with aiofiles.open(conversations_file, 'w', encoding='utf-8', newline='') as f:
            writer = csv.writer(await f.__aenter__())
            await writer.writerow([
                'timestamp', 'user_id', 'username', 'question', 'answer'
            ])
    
    logger.info("База данных инициализирована")

async def save_proposal(proposal_data: Dict[str, Any]):
    """Сохранение заявки рекламодателя"""
    
    proposals_file = 'data/proposals.csv'
    
    try:
        # Добавляем запись в CSV файл
        async with aiofiles.open(proposals_file, 'a', encoding='utf-8', newline='') as f:
            writer = csv.writer(await f.__aenter__())
            await writer.writerow([
                proposal_data['timestamp'].strftime('%Y-%m-%d %H:%M:%S'),
                proposal_data['user_id'],
                proposal_data['username'], 
                proposal_data['full_name'],
                proposal_data['proposal']
            ])
        
        logger.info(f"Заявка сохранена: пользователь {proposal_data['username']}")
        
    except Exception as e:
        logger.error(f"Ошибка сохранения заявки: {e}")
        raise

async def save_conversation(conversation_data: Dict[str, Any]):
    """Сохранение переписки с ассистентом"""
    
    conversations_file = 'data/conversations.csv'
    
    try:
        # Добавляем запись в CSV файл
        async with aiofiles.open(conversations_file, 'a', encoding='utf-8', newline='') as f:
            writer = csv.writer(await f.__aenter__())
            await writer.writerow([
                conversation_data['timestamp'].strftime('%Y-%m-%d %H:%M:%S'),
                conversation_data['user_id'],
                conversation_data['username'],
                conversation_data['question'],
                conversation_data['answer']
            ])
        
        logger.info(f"Переписка сохранена: пользователь {conversation_data['username']}")
        
    except Exception as e:
        logger.error(f"Ошибка сохранения переписки: {e}")
        raise

async def get_proposals_count() -> int:
    """Получение количества заявок"""
    
    proposals_file = 'data/proposals.csv'
    
    try:
        if not os.path.exists(proposals_file):
            return 0
            
        async with aiofiles.open(proposals_file, 'r', encoding='utf-8') as f:
            content = await f.read()
            lines = content.strip().split('\n')
            return len(lines) - 1  # Минус заголовок
            
    except Exception as e:
        logger.error(f"Ошибка получения количества заявок: {e}")
        return 0

async def get_conversations_count() -> int:
    """Получение количества переписок"""
    
    conversations_file = 'data/conversations.csv'
    
    try:
        if not os.path.exists(conversations_file):
            return 0
            
        async with aiofiles.open(conversations_file, 'r', encoding='utf-8') as f:
            content = await f.read()
            lines = content.strip().split('\n')
            return len(lines) - 1  # Минус заголовок
            
    except Exception as e:
        logger.error(f"Ошибка получения количества переписок: {e}")
        return 0

# Дополнительные функции для Google Sheets (опционально)

async def save_to_google_sheets(data: Dict[str, Any], sheet_type: str = 'proposals'):
    """
    Сохранение данных в Google Sheets (требует настройки Google API)
    
    Args:
        data: Данные для сохранения
        sheet_type: Тип листа ('proposals' или 'conversations')
    """
    
    # TODO: Реализовать интеграцию с Google Sheets API
    # Для этого нужно:
    # 1. Установить google-auth, google-auth-oauthlib, google-auth-httplib2, google-api-python-client
    # 2. Настроить credentials
    # 3. Создать функции для работы с Google Sheets API
    
    logger.info(f"Google Sheets integration не настроена для {sheet_type}")
    pass