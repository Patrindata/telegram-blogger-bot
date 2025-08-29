#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Интеграция с Perplexity API для AI-ассистента
"""

import httpx
import logging
from typing import Optional
from config import BLOGGER_PROFILE

logger = logging.getLogger(__name__)

async def get_ai_response(question: str, config) -> str:
    """
    Получение ответа от Perplexity API
    
    Args:
        question: Вопрос пользователя
        config: Объект конфигурации с API ключом
        
    Returns:
        str: Ответ от AI
    """
    
    if not config.PERPLEXITY_API_KEY:
        logger.error("Perplexity API ключ не настроен")
        return "Извините, сервис ассистента временно недоступен."
    
    # Контекст о блогере для более точных ответов
    blogger_context = f"""
Ты - AI-ассистент блогера {config.BLOGGER_NAME}. 

Информация о блогере:
- Имя: {BLOGGER_PROFILE['name']}
- Описание: {BLOGGER_PROFILE['description']}
- Каналы: {BLOGGER_PROFILE['channels']}
- Примеры сотрудничества: {BLOGGER_PROFILE['collaboration_examples']}  
- Расценки: {BLOGGER_PROFILE['rates']}
- Контакт: {BLOGGER_PROFILE['contact']}

Отвечай от имени ассистента блогера, используй эту информацию для ответов на вопросы о статистике, расценках, форматах рекламы и сотрудничестве. Отвечай на русском языке, будь дружелюбным и профессиональным.
"""
    
    try:
        # Формируем запрос к Perplexity API
        headers = {
            "Authorization": f"Bearer {config.PERPLEXITY_API_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "llama-3.1-sonar-small-128k-online",
            "messages": [
                {
                    "role": "system", 
                    "content": blogger_context
                },
                {
                    "role": "user",
                    "content": question
                }
            ],
            "max_tokens": 1000,
            "temperature": 0.7,
            "stream": False
        }
        
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                "https://api.perplexity.ai/chat/completions",
                headers=headers,
                json=payload
            )
            
            if response.status_code == 200:
                result = response.json()
                answer = result["choices"][0]["message"]["content"]
                
                # Ограничиваем длину ответа для Telegram
                if len(answer) > 3000:
                    answer = answer[:2900] + "...\n\n[Ответ сокращен]"
                
                logger.info(f"Получен ответ от Perplexity API")
                return answer
                
            elif response.status_code == 401:
                logger.error("Неверный API ключ Perplexity")
                return "Ошибка авторизации API. Обратитесь к администратору."
                
            elif response.status_code == 429:
                logger.error("Превышен лимит запросов Perplexity API")
                return "Слишком много запросов. Попробуйте через несколько минут."
                
            else:
                logger.error(f"Ошибка Perplexity API: {response.status_code}")
                return "Произошла ошибка при обращении к сервису. Попробуйте позже."
                
    except httpx.TimeoutException:
        logger.error("Таймаут запроса к Perplexity API")
        return "Сервис временно недоступен. Попробуйте позже."
        
    except Exception as e:
        logger.error(f"Ошибка при запросе к Perplexity API: {e}")
        return "Произошла техническая ошибка. Попробуйте позже или обратитесь к администратору."

async def test_perplexity_connection(config) -> bool:
    """
    Тестирование подключения к Perplexity API
    
    Args:
        config: Объект конфигурации
        
    Returns:
        bool: True если подключение успешно
    """
    
    if not config.PERPLEXITY_API_KEY:
        logger.error("Perplexity API ключ не настроен")
        return False
    
    try:
        headers = {
            "Authorization": f"Bearer {config.PERPLEXITY_API_KEY}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": "llama-3.1-sonar-small-128k-online",
            "messages": [
                {
                    "role": "user",
                    "content": "Привет! Это тестовое сообщение."
                }
            ],
            "max_tokens": 50
        }
        
        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.post(
                "https://api.perplexity.ai/chat/completions",
                headers=headers,
                json=payload
            )
            
            if response.status_code == 200:
                logger.info("Perplexity API подключение успешно")
                return True
            else:
                logger.error(f"Ошибка тестирования Perplexity API: {response.status_code}")
                return False
                
    except Exception as e:
        logger.error(f"Ошибка тестирования Perplexity API: {e}")
        return False

# Предустановленные ответы для базовых вопросов (фолбек)
FALLBACK_ANSWERS = {
    "расценки": """
💰 Актуальные расценки:
• Пост в канале: от 35,000₽
• Stories (серия): от 20,000₽  
• Видео-обзор: от 80,000₽
• Комплексные пакеты: от 45,000₽

Для уточнения индивидуальных условий свяжитесь с нами напрямую.
""",
    
    "статистика": """
📊 Основная статистика:
• Подписчики: 52,341
• Средний охват: 18,500
• Вовлеченность: 6.2%
• Аудитория: 25-35 лет (45%)

Подробную аналитику смотрите в разделе "О блогере и статистика каналов".
""",
    
    "форматы": """
🎯 Доступные форматы:
• Посты в канале
• Stories и серии Stories
• Видео-обзоры и ролики
• Прямые эфиры
• Комплексные рекламные кампании

Каждый формат адаптируется под ваши задачи.
""",
    
    "контакты": """
📞 Контакты для связи:
• Telegram: @blogger_manager
• Email: contact@blogger.com
• Время ответа: 2-4 часа в рабочие дни

Для срочных вопросов пишите в Telegram.
"""
}

def get_fallback_answer(question: str) -> Optional[str]:
    """
    Получение предустановленного ответа
    
    Args:
        question: Вопрос пользователя
        
    Returns:
        Optional[str]: Предустановленный ответ или None
    """
    
    question_lower = question.lower()
    
    for keyword, answer in FALLBACK_ANSWERS.items():
        if keyword in question_lower:
            return answer
            
    return None