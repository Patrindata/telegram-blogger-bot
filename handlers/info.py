#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Обработчик информации о блогере
"""

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InputMediaPhoto, FSInputFile
from aiogram.utils.keyboard import InlineKeyboardBuilder
import os
import logging

logger = logging.getLogger(__name__)
router = Router()

def get_info_keyboard():
    """Клавиатура для раздела информации о блогере"""
    builder = InlineKeyboardBuilder()
    
    builder.button(
        text="📈 Посмотреть статистику",
        callback_data="show_statistics"
    )
    builder.button(
        text="🎯 Примеры работ", 
        callback_data="show_examples"
    )
    builder.button(
        text="💰 Расценки",
        callback_data="show_rates"
    )
    builder.button(
        text="◀️ Назад в меню",
        callback_data="back_to_menu"
    )
    
    builder.adjust(1)
    return builder.as_markup()

def get_back_to_info_keyboard():
    """Клавиатура возврата к информации о блогере"""
    builder = InlineKeyboardBuilder()
    
    builder.button(
        text="◀️ Назад к информации",
        callback_data="blogger_info"
    )
    builder.button(
        text="🏠 Главное меню", 
        callback_data="back_to_menu"
    )
    
    builder.adjust(2)
    return builder.as_markup()

async def show_blogger_info(callback: CallbackQuery):
    """Показ основной информации о блогере"""
    
    config = callback.message.bot.workflow_data['config']
    
    # Основная информация о блогере
    info_text = f"""
👨‍💼 <b>О блогере {config.BLOGGER_NAME}</b>

{config.BLOGGER_BIO}

<b>📊 Краткая статистика:</b>
• Основной канал: 50K+ подписчиков
• Средний охват: 15-25K просмотров
• Вовлеченность: 5-7%
• Средний возраст аудитории: 25-35 лет

<b>🎯 Специализация:</b>
• Образовательный контент
• Бизнес и технологии  
• Обзоры продуктов и сервисов
• Личная эффективность

<b>💼 Опыт работы с брендами:</b>
• 3+ года коммерческих интеграций
• 100+ успешных рекламных кампаний
• Работа с IT, EdTech, FinTech компаниями

Выберите, что хотите посмотреть подробнее:
"""
    
    keyboard = get_info_keyboard()
    
    try:
        # Попытка отправить с фото блогера
        blogger_photo_path = config.BLOGGER_PHOTO_PATH
        
        if os.path.exists(blogger_photo_path):
            photo = FSInputFile(blogger_photo_path)
            await callback.message.edit_media(
                media=InputMediaPhoto(
                    media=photo,
                    caption=info_text
                ),
                reply_markup=keyboard
            )
        else:
            # Если фото нет, отправляем только текст
            await callback.message.edit_text(
                text=info_text,
                reply_markup=keyboard
            )
            
        await callback.answer()
        
    except Exception as e:
        logger.error(f"Ошибка при показе информации о блогере: {e}")
        
        # Fallback - отправляем только текст
        try:
            await callback.message.edit_text(
                text=info_text,
                reply_markup=keyboard
            )
            await callback.answer()
        except:
            await callback.answer("Произошла ошибка")

@router.callback_query(F.data == "blogger_info")
async def handle_blogger_info(callback: CallbackQuery):
    """Обработка нажатия кнопки информации о блогере"""
    await show_blogger_info(callback)

@router.callback_query(F.data == "show_statistics")
async def show_statistics(callback: CallbackQuery):
    """Показ подробной статистики"""
    
    config = callback.message.bot.workflow_data['config']
    
    statistics_text = """
📈 <b>Подробная статистика каналов</b>

<b>🔥 Основной канал:</b>
• Подписчики: 52,341
• Средний охват поста: 18,500
• Вовлеченность: 6.2%
• Прирост за месяц: +2,100 подписчиков

<b>👥 Демография аудитории:</b>
• Мужчины: 68%
• Женщины: 32%
• Возраст 18-24: 15%
• Возраст 25-34: 45%
• Возраст 35-44: 30%
• Возраст 45+: 10%

<b>🌍 География (топ-5):</b>
• Россия: 78%
• Украина: 8%
• Беларусь: 5%
• Казахстан: 4%
• Другие: 5%

<b>⏰ Пик активности:</b>
• Будни: 19:00-22:00
• Выходные: 12:00-15:00, 20:00-23:00

<b>📱 Устройства:</b>
• Мобильные: 85%
• Десктоп: 15%
"""
    
    keyboard = get_back_to_info_keyboard()
    
    # Пытаемся отправить скриншоты статистики
    statistics_folder = config.STATISTICS_FOLDER
    
    try:
        # Ищем файлы статистики
        if os.path.exists(statistics_folder):
            stat_files = [f for f in os.listdir(statistics_folder) 
                         if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
            
            if stat_files:
                # Отправляем первый скриншот с текстом
                first_stat = os.path.join(statistics_folder, stat_files[0])
                photo = FSInputFile(first_stat)
                
                await callback.message.edit_media(
                    media=InputMediaPhoto(
                        media=photo,
                        caption=statistics_text
                    ),
                    reply_markup=keyboard
                )
                
                # Отправляем остальные скриншоты
                for stat_file in stat_files[1:]:
                    stat_path = os.path.join(statistics_folder, stat_file)
                    photo = FSInputFile(stat_path)
                    await callback.message.answer_photo(photo=photo)
            else:
                # Нет скриншотов, отправляем только текст
                await callback.message.edit_text(
                    text=statistics_text,
                    reply_markup=keyboard
                )
        else:
            await callback.message.edit_text(
                text=statistics_text,
                reply_markup=keyboard
            )
            
        await callback.answer()
        
    except Exception as e:
        logger.error(f"Ошибка при показе статистики: {e}")
        await callback.answer("Произошла ошибка при загрузке статистики")

@router.callback_query(F.data == "show_examples")
async def show_examples(callback: CallbackQuery):
    """Показ примеров работ"""
    
    examples_text = """
🎯 <b>Примеры успешных интеграций</b>

<b>📱 Пример 1: IT-продукт</b>
• Формат: Пост + Stories
• Охват: 22,000 просмотров
• Переходы: 1,200 (+5.5% CTR)
• Конверсии: 180 регистраций

<b>💳 Пример 2: Финтех-сервис</b>
• Формат: Видео-обзор
• Охват: 35,000 просмотров  
• Engagement: 8.2%
• Результат: 450 установок приложения

<b>📚 Пример 3: Образовательный курс</b>
• Формат: Серия постов (3 поста)
• Суммарный охват: 48,000
• Переходы на сайт: 2,100
• Продажи: 67 курсов (+ROI 320%)

<b>🛒 Пример 4: E-commerce</b>
• Формат: Stories + Пост
• Охват: 19,500 
• Использование промокода: 280 раз
• Сумма продаж: 840,000₽

<b>📈 Средние показатели:</b>
• CTR: 4.5-6.8%
• Конверсия в заявку: 2.1-3.5%
• Рост узнаваемости бренда: +45%

<i>*Все данные подтверждены аналитикой и отчетами</i>
"""
    
    keyboard = get_back_to_info_keyboard()
    
    try:
        await callback.message.edit_text(
            text=examples_text,
            reply_markup=keyboard
        )
        await callback.answer()
        
    except Exception as e:
        logger.error(f"Ошибка при показе примеров: {e}")
        await callback.answer("Произошла ошибка")

@router.callback_query(F.data == "show_rates")
async def show_rates(callback: CallbackQuery):
    """Показ расценок"""
    
    rates_text = """
💰 <b>Расценки на рекламные интеграции</b>

<b>📝 Публикации в канале:</b>
• Обычный пост: 35,000₽
• Пост с опросом: 40,000₽
• Карусель (2-10 слайдов): 45,000₽
• Пин поста (24 часа): +15,000₽

<b>📱 Stories:</b>
• 1 сторис: 8,000₽
• Серия сторис (3-5): 20,000₽
• Сторис с опросом/вопросами: 12,000₽

<b>🎥 Видео-контент:</b>
• Короткое видео (до 1 мин): 50,000₽
• Подробный обзор (3-7 мин): 80,000₽
• Прямой эфир (30-60 мин): 120,000₽

<b>📦 Комплексные пакеты:</b>
• Базовый (пост + 2 сторис): 45,000₽
• Стандарт (пост + 5 сторис): 55,000₽
• Премиум (2 поста + 5 сторис + видео): 120,000₽

<b>🎁 Дополнительные услуги:</b>
• Создание креативов: от 15,000₽
• Копирайтинг: от 8,000₽
• Отчет об эффективности: 5,000₽
• Репост через 1 месяц: 50% от стоимости

<b>💡 Скидки:</b>
• Долгосрочное сотрудничество: до -20%
• Социальные проекты: до -50%
• Стартапы: индивидуальные условия

<i>Все цены указаны без НДС. Возможна оплата по безналу.</i>

<b>📞 Для обсуждения индивидуальных условий свяжитесь с нами!</b>
"""
    
    keyboard = get_back_to_info_keyboard()
    
    try:
        await callback.message.edit_text(
            text=rates_text,
            reply_markup=keyboard
        )
        await callback.answer()
        
    except Exception as e:
        logger.error(f"Ошибка при показе расценок: {e}")
        await callback.answer("Произошла ошибка")