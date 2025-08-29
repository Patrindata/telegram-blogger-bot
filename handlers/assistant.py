#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
AI-ассистент блогера на основе Perplexity API
"""

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.utils.keyboard import InlineKeyboardBuilder
from utils.perplexity_api import get_ai_response
from utils.database import save_conversation
import logging
from datetime import datetime

logger = logging.getLogger(__name__)
router = Router()

class AssistantStates(StatesGroup):
    """Состояния для работы с ассистентом"""
    waiting_for_question = State()

def get_assistant_keyboard():
    """Клавиатура для ассистента"""
    builder = InlineKeyboardBuilder()
    
    builder.button(
        text="❓ Часто задаваемые вопросы",
        callback_data="show_faq"
    )
    builder.button(
        text="📞 Связаться напрямую", 
        callback_data="direct_contact"
    )
    builder.button(
        text="🏠 Главное меню",
        callback_data="back_to_menu"
    )
    
    builder.adjust(1)
    return builder.as_markup()

def get_back_to_assistant_keyboard():
    """Клавиатура возврата к ассистенту"""
    builder = InlineKeyboardBuilder()
    
    builder.button(
        text="❓ Задать еще вопрос",
        callback_data="ai_assistant"
    )
    builder.button(
        text="🏠 Главное меню",
        callback_data="back_to_menu"
    )
    
    builder.adjust(1)
    return builder.as_markup()

async def show_assistant_intro(callback: CallbackQuery, state: FSMContext = None):
    """Показ приветствия ассистента"""
    
    config = callback.message.bot.workflow_data['config']
    
    assistant_text = f"""
🤖 <b>AI-Ассистент блогера {config.BLOGGER_NAME}</b>

Привет! Я умный помощник, который знает всё о нашем блогере и его деятельности.

<b>Я могу ответить на вопросы о:</b>
• 📊 Статистике и аналитике каналов
• 💰 Расценках и условиях сотрудничества  
• 🎯 Форматах рекламных интеграций
• 👥 Аудитории и её интересах
• 📈 Эффективности рекламных кампаний
• 🛠 Технических возможностях
• 📅 Сроках выполнения проектов

<b>Напишите любой вопрос, и я отвечу в течение 2 минут!</b>

<i>Например:</i>
• "Какая аудитория у блогера?"
• "Сколько стоит реклама в Stories?"
• "Какие форматы интеграций доступны?"
• "Когда лучше размещать рекламу?"

Также вы можете воспользоваться готовыми вариантами ниже:
"""
    
    keyboard = get_assistant_keyboard()
    
    try:
        await callback.message.edit_text(
            text=assistant_text,
            reply_markup=keyboard
        )
        
        # Устанавливаем состояние ожидания вопроса
        if state:
            await state.set_state(AssistantStates.waiting_for_question)
        
        await callback.answer()
        
    except Exception as e:
        logger.error(f"Ошибка при показе ассистента: {e}")
        await callback.answer("Произошла ошибка")

@router.callback_query(F.data == "ai_assistant")
async def handle_ai_assistant(callback: CallbackQuery, state: FSMContext):
    """Обработка нажатия кнопки AI-ассистента"""
    await show_assistant_intro(callback, state)

@router.message(AssistantStates.waiting_for_question)
async def process_question(message: Message, state: FSMContext):
    """Обработка вопроса к ассистенту"""
    
    user_question = message.text
    user_id = message.from_user.id
    username = message.from_user.username or "Не указан"
    
    # Показываем, что бот думает
    thinking_message = await message.answer("🤔 Обрабатываю ваш вопрос...")
    
    try:
        config = message.bot.workflow_data['config']
        
        # Получаем ответ от AI
        ai_response = await get_ai_response(user_question, config)
        
        # Удаляем сообщение "думает"
        await thinking_message.delete()
        
        # Отправляем ответ
        response_text = f"""
🤖 <b>Ответ ассистента:</b>

{ai_response}

<i>Если у вас есть еще вопросы, задавайте их!</i>
"""
        
        keyboard = get_back_to_assistant_keyboard()
        
        await message.answer(
            text=response_text,
            reply_markup=keyboard
        )
        
        # Сохраняем переписку
        await save_conversation({
            'user_id': user_id,
            'username': username,
            'question': user_question,
            'answer': ai_response,
            'timestamp': datetime.now()
        })
        
        logger.info(f"Обработан вопрос от пользователя {username} ({user_id})")
        
        # Оставляем состояние активным для продолжения диалога
        
    except Exception as e:
        logger.error(f"Ошибка при обработке вопроса: {e}")
        
        # Удаляем сообщение "думает"
        try:
            await thinking_message.delete()
        except:
            pass
        
        error_text = """
❌ <b>Произошла ошибка</b>

Не удалось получить ответ от ассистента. Попробуйте:
• Переформулировать вопрос
• Задать более конкретный вопрос
• Обратиться к разделу FAQ

Или свяжитесь с нами напрямую.
"""
        
        await message.answer(
            text=error_text,
            reply_markup=get_back_to_assistant_keyboard()
        )

@router.callback_query(F.data == "show_faq")
async def show_faq(callback: CallbackQuery):
    """Показ часто задаваемых вопросов"""
    
    faq_text = """
❓ <b>Часто задаваемые вопросы</b>

<b>🔸 Какие форматы рекламы доступны?</b>
Мы предлагаем посты, Stories, видео-обзоры, прямые эфиры и комплексные кампании.

<b>🔸 Сколько времени займет создание контента?</b>
Обычно 3-5 рабочих дней для постов, до 7 дней для видео-контента.

<b>🔸 Предоставляете ли отчеты об эффективности?</b>
Да, подробные отчеты с аналитикой предоставляются в течение 48 часов после публикации.

<b>🔸 Возможна ли оплата по результату?</b>
Мы работаем по предоплате, но готовы обсудить индивидуальные условия для долгосрочного сотрудничества.

<b>🔸 Есть ли ограничения по тематике?</b>
Мы не рекламируем: азартные игры, алкоголь, табак, финансовые пирамиды, контент 18+.

<b>🔸 Как быстро отвечаете на заявки?</b>
В рабочее время (10:00-19:00 МСК) отвечаем в течение 2-4 часов.

<b>🔸 Предоставляете ли скидки?</b>
Да, для долгосрочного сотрудничества, социальных проектов и стартапов.

<b>🔸 Можно ли внести правки в контент?</b>
Одна правка включена в стоимость, дополнительные - по согласованию.
"""
    
    keyboard = get_back_to_assistant_keyboard()
    
    try:
        await callback.message.edit_text(
            text=faq_text,
            reply_markup=keyboard
        )
        await callback.answer()
        
    except Exception as e:
        logger.error(f"Ошибка при показе FAQ: {e}")
        await callback.answer("Произошла ошибка")

@router.callback_query(F.data == "direct_contact")
async def show_direct_contact(callback: CallbackQuery):
    """Показ контактов для прямой связи"""
    
    config = callback.message.bot.workflow_data['config']
    
    contact_text = f"""
📞 <b>Прямые контакты для связи</b>

<b>Для срочных вопросов и переговоров:</b>

📱 <b>Telegram:</b> @blogger_manager
📧 <b>Email:</b> {config.ADMIN_EMAIL or 'contact@blogger.com'}
🌐 <b>Сайт:</b> blogger-website.com

<b>📝 Менеджер по рекламе:</b>
• Анна Иванова
• Telegram: @anna_blogger_ads
• Время работы: 10:00-19:00 (МСК)
• Ответ в течение 2-4 часов

<b>🎯 Для технических вопросов:</b>
• Telegram: @tech_support_blogger
• Email: tech@blogger.com

<b>💡 Рекомендуем:</b>
Для максимально быстрого ответа пишите в Telegram с пометкой "Реклама" и кратким описанием задачи.

<i>Мы всегда на связи и готовы к сотрудничеству! 🚀</i>
"""
    
    keyboard = get_back_to_assistant_keyboard()
    
    try:
        await callback.message.edit_text(
            text=contact_text,
            reply_markup=keyboard
        )
        await callback.answer()
        
    except Exception as e:
        logger.error(f"Ошибка при показе контактов: {e}")
        await callback.answer("Произошла ошибка")