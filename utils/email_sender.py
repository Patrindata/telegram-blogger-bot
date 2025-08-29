#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Отправка email уведомлений
"""

import smtplib
import logging
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.header import Header
from datetime import datetime
from typing import Dict, Any

logger = logging.getLogger(__name__)

async def send_proposal_email(config, proposal_data: Dict[str, Any]):
    """
    Отправка заявки рекламодателя на email
    
    Args:
        config: Объект конфигурации
        proposal_data: Данные заявки
    """
    
    if not config.EMAIL_USER or not config.ADMIN_EMAIL:
        logger.warning("Email настройки не заданы")
        return
    
    try:
        # Создаем сообщение
        msg = MIMEMultipart()
        msg['From'] = config.EMAIL_USER
        msg['To'] = config.ADMIN_EMAIL
        msg['Subject'] = Header(
            f"Новая заявка от рекламодателя - {proposal_data['full_name']}", 
            'utf-8'
        )
        
        # Тело письма
        email_body = f"""
Получена новая заявка от рекламодателя через телеграм-бот!

Информация о пользователе:
• Имя: {proposal_data['full_name']}
• Username: @{proposal_data['username']}
• Время: {proposal_data['timestamp'].strftime('%d.%m.%Y %H:%M:%S')}

Текст предложения:
{proposal_data['proposal']}

---
Отправлено автоматически из телеграм-бота блогера
"""
        
        msg.attach(MIMEText(email_body, 'plain', 'utf-8'))
        
        # Отправляем письмо
        server = smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT)
        server.starttls()
        server.login(config.EMAIL_USER, config.EMAIL_PASSWORD)
        
        text = msg.as_string()
        server.sendmail(config.EMAIL_USER, config.ADMIN_EMAIL, text)
        server.quit()
        
        logger.info(f"Email уведомление отправлено: {proposal_data['username']}")
        
    except Exception as e:
        logger.error(f"Ошибка отправки email: {e}")

async def send_test_email(config):
    """
    Отправка тестового email для проверки настроек
    
    Args:
        config: Объект конфигурации
    """
    
    if not config.EMAIL_USER or not config.ADMIN_EMAIL:
        logger.error("Email настройки не заданы")
        return False
    
    try:
        msg = MIMEMultipart()
        msg['From'] = config.EMAIL_USER
        msg['To'] = config.ADMIN_EMAIL
        msg['Subject'] = Header("Тест настройки email бота блогера", 'utf-8')
        
        email_body = f"""
Тестовое письмо для проверки настроек email.

Если вы получили это письмо, значит настройки email корректны.

Время отправки: {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}

---
Телеграм-бот блогера готов к работе!
"""
        
        msg.attach(MIMEText(email_body, 'plain', 'utf-8'))
        
        server = smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT)
        server.starttls()
        server.login(config.EMAIL_USER, config.EMAIL_PASSWORD)
        
        text = msg.as_string()
        server.sendmail(config.EMAIL_USER, config.ADMIN_EMAIL, text)
        server.quit()
        
        logger.info("Тестовое email отправлено успешно")
        return True
        
    except Exception as e:
        logger.error(f"Ошибка отправки тестового email: {e}")
        return False

async def send_daily_report(config, stats: Dict[str, int]):
    """
    Отправка ежедневного отчета
    
    Args:
        config: Объект конфигурации  
        stats: Статистика (количество заявок, переписок и т.д.)
    """
    
    if not config.EMAIL_USER or not config.ADMIN_EMAIL:
        logger.warning("Email настройки не заданы")
        return
    
    try:
        msg = MIMEMultipart()
        msg['From'] = config.EMAIL_USER
        msg['To'] = config.ADMIN_EMAIL
        msg['Subject'] = Header(
            f"Ежедневный отчет бота - {datetime.now().strftime('%d.%m.%Y')}", 
            'utf-8'
        )
        
        email_body = f"""
Ежедневный отчет работы телеграм-бота блогера

Статистика за {datetime.now().strftime('%d.%m.%Y')}:

• Новых заявок: {stats.get('new_proposals', 0)}
• Вопросов ассистенту: {stats.get('assistant_questions', 0)}  
• Всего пользователей за день: {stats.get('daily_users', 0)}
• Уникальных пользователей: {stats.get('unique_users', 0)}

Общая статистика:
• Всего заявок: {stats.get('total_proposals', 0)}
• Всего переписок: {stats.get('total_conversations', 0)}

---
Автоматический отчет телеграм-бота блогера
"""
        
        msg.attach(MIMEText(email_body, 'plain', 'utf-8'))
        
        server = smtplib.SMTP(config.SMTP_SERVER, config.SMTP_PORT)
        server.starttls()
        server.login(config.EMAIL_USER, config.EMAIL_PASSWORD)
        
        text = msg.as_string()
        server.sendmail(config.EMAIL_USER, config.ADMIN_EMAIL, text)
        server.quit()
        
        logger.info("Ежедневный отчет отправлен")
        
    except Exception as e:
        logger.error(f"Ошибка отправки ежедневного отчета: {e}")