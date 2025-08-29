#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Обработчик стартового меню
"""

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery
from aiogram.filters import Command
from aiogram.utils.keyboard import InlineKeyboardBuilder
from aiogram.types import InputMediaPhoto, FSInputFile
import os
import logging

logger = logging.getLogger(__name__)
router = Router()

def get_start_keyboard():
    """Создание клавиатуры главного меню"""
    builder = InlineKeyboardBuilder()
    
    builder.button(
        text="📝 Написать предложение",
        callback_data="write_proposal"
    )
    builder.button(
        text="📊 О блогере и статистика каналов", 
        callback_data="blogger_info"
    )
    builder.button(
        text="🤖 Ассистент блогера",
        callback_data="ai_assistant"
    )
    
    builder.adjust(1)  # По одной кнопке в ряду
    return builder.as_markup()

@router.message(Command("start"))
async def cmd_start(message: Message):
    """Обработчик команды /start"""
    
    config = message.bot.workflow_data['config']
    
    # Путь к приветственному баннеру
    banner_path = config.WELCOME_BANNER_PATH
    
    # Приветственный текст
    welcome_text = f"""
🎉 <b>Добро пожаловать!</b>

Привет! Я бот блогера <b>{config.BLOGGER_NAME}</b>.

Здесь вы можете:
• Отправить коммерческое предложение
• Узнать о блогере и посмотреть статистику каналов  
• Задать вопросы AI-ассистенту

Выберите нужное действие:
"""
    
    keyboard = get_start_keyboard()
    
    try:
        # Попытка отправить изображение с текстом
        if os.path.exists(banner_path):
            photo = FSInputFile(banner_path)
            await message.answer_photo(
                photo=photo,
                caption=welcome_text,
                reply_markup=keyboard
            )
        else:
            # Если изображения нет, отправляем только текст
            logger.warning(f"Приветственный баннер не найден: {banner_path}")
            await message.answer(
                text=welcome_text,
                reply_markup=keyboard
            )
            
    except Exception as e:
        logger.error(f"Ошибка при отправке приветствия: {e}")
        # В случае ошибки отправляем только текст
        await message.answer(
            text=welcome_text,
            reply_markup=keyboard
        )

@router.callback_query(F.data == "back_to_menu")
async def back_to_menu(callback: CallbackQuery):
    """Возврат к главному меню"""
    
    config = callback.message.bot.workflow_data['config']
    
    welcome_text = f"""
🎉 <b>Главное меню</b>

Бот блогера <b>{config.BLOGGER_NAME}</b>

Выберите действие:
"""
    
    keyboard = get_start_keyboard()
    
    try:
        # Редактирование сообщения
        await callback.message.edit_text(
            text=welcome_text,
            reply_markup=keyboard
        )
        await callback.answer()
        
    except Exception as e:
        logger.error(f"Ошибка при возврате в меню: {e}")
        await callback.answer("Произошла ошибка")

@router.callback_query(F.data == "write_proposal")
async def write_proposal_callback(callback: CallbackQuery):
    """Переход к написанию предложения"""
    from handlers.proposal import show_proposal_form
    await show_proposal_form(callback)

@router.callback_query(F.data == "blogger_info") 
async def blogger_info_callback(callback: CallbackQuery):
    """Переход к информации о блогере"""
    from handlers.info import show_blogger_info
    await show_blogger_info(callback)

@router.callback_query(F.data == "ai_assistant")
async def ai_assistant_callback(callback: CallbackQuery):
    """Переход к AI-ассистенту"""
    from handlers.assistant import show_assistant_intro
    await show_assistant_intro(callback)