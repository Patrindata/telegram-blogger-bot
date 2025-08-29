#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Обработчик заявок рекламодателей
"""

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from utils.database import save_proposal
from utils.email_sender import send_proposal_email
import logging
from datetime import datetime

logger = logging.getLogger(__name__)
router = Router()

class ProposalStates(StatesGroup):
    """Состояния для обработки заявок"""
    waiting_for_proposal = State()

def get_proposal_keyboard():
    """Клавиатура для формы предложения"""
    builder = InlineKeyboardBuilder()
    builder.button(
        text="🏠 Вернуться в главное меню",
        callback_data="back_to_menu"
    )
    return builder.as_markup()

def get_back_keyboard():
    """Клавиатура с кнопкой назад"""
    builder = InlineKeyboardBuilder()
    builder.button(
        text="◀️ Назад", 
        callback_data="back_to_menu"
    )
    return builder.as_markup()

async def show_proposal_form(callback: CallbackQuery, state: FSMContext = None):
    """Показ формы для отправки предложения"""
    
    proposal_text = """
📝 <b>Форма для коммерческого предложения</b>

Расскажите о себе, о вашем товаре, какая нужна интеграция и оставьте контакты для быстрой обратной связи.

<i>Пожалуйста, укажите:</i>
• Ваша компания/бренд
• Описание товара/услуги  
• Тип интеграции (пост, сторис, видео)
• Ваши контактные данные
• Бюджет (если готовы озвучить)

Напишите ваше предложение одним сообщением 👇

<i>Чтобы вернуться назад, нажмите кнопку ниже</i>
"""
    
    keyboard = get_proposal_keyboard()
    
    try:
        await callback.message.edit_text(
            text=proposal_text,
            reply_markup=keyboard
        )
        
        # Устанавливаем состояние ожидания предложения
        if state:
            await state.set_state(ProposalStates.waiting_for_proposal)
        
        await callback.answer()
        
    except Exception as e:
        logger.error(f"Ошибка при показе формы предложения: {e}")
        await callback.answer("Произошла ошибка")

@router.callback_query(F.data == "write_proposal")
async def handle_write_proposal(callback: CallbackQuery, state: FSMContext):
    """Обработка нажатия кнопки 'Написать предложение'"""
    await show_proposal_form(callback, state)

@router.message(ProposalStates.waiting_for_proposal)
async def process_proposal(message: Message, state: FSMContext):
    """Обработка полученного предложения"""
    
    try:
        # Получаем данные пользователя
        user_id = message.from_user.id
        username = message.from_user.username or "Не указан"
        full_name = message.from_user.full_name or "Не указано"
        proposal_text = message.text
        timestamp = datetime.now()
        
        # Сохраняем заявку в базу данных/файл
        await save_proposal({
            'user_id': user_id,
            'username': username,
            'full_name': full_name,
            'proposal': proposal_text,
            'timestamp': timestamp
        })
        
        # Отправляем на email (если настроено)
        config = message.bot.workflow_data['config']
        if config.ADMIN_EMAIL and config.EMAIL_USER:
            await send_proposal_email(config, {
                'username': username,
                'full_name': full_name,
                'proposal': proposal_text,
                'timestamp': timestamp
            })
        
        # Уведомляем админа в телеграм (если настроено)
        if config.ADMIN_CHAT_ID:
            admin_notification = f"""
🚨 <b>Новая заявка от рекламодателя!</b>

👤 <b>Пользователь:</b> {full_name}
🆔 <b>Username:</b> @{username}
🆔 <b>User ID:</b> {user_id}
📅 <b>Время:</b> {timestamp.strftime('%d.%m.%Y %H:%M')}

📝 <b>Предложение:</b>
{proposal_text}
"""
            try:
                await message.bot.send_message(
                    chat_id=config.ADMIN_CHAT_ID,
                    text=admin_notification
                )
            except Exception as e:
                logger.error(f"Ошибка отправки уведомления админу: {e}")
        
        # Подтверждение пользователю
        success_text = """
✅ <b>Спасибо! Ваше предложение получено</b>

Мы свяжемся с вами в ближайшее время.

Если у вас есть дополнительные вопросы, вы можете обратиться к нашему AI-ассистенту.
"""
        
        keyboard = get_back_keyboard()
        
        await message.answer(
            text=success_text,
            reply_markup=keyboard
        )
        
        # Сбрасываем состояние
        await state.clear()
        
        logger.info(f"Получена заявка от пользователя {username} ({user_id})")
        
    except Exception as e:
        logger.error(f"Ошибка при обработке предложения: {e}")
        
        error_text = """
❌ <b>Произошла ошибка</b>

Не удалось сохранить ваше предложение. Попробуйте еще раз или свяжитесь с нами напрямую.
"""
        
        await message.answer(
            text=error_text,
            reply_markup=get_back_keyboard()
        )
        
        await state.clear()

# Обработчик для текстовых сообщений вне состояний
@router.message(F.text)
async def handle_random_message(message: Message):
    """Обработка случайных текстовых сообщений"""
    
    response_text = """
🤔 Я не понимаю ваше сообщение.

Для начала работы нажмите /start или выберите действие из меню.
"""
    
    keyboard = get_back_keyboard()
    
    await message.answer(
        text=response_text,
        reply_markup=keyboard
    )