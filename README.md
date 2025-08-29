# Телеграм-бот для блогера

Полнофункциональный телеграм-бот для работы с рекламодателями, включающий AI-ассистента на базе Perplexity API.

## Возможности

- 🎯 **Приветственный экран** с красивым баннером и меню
- 📝 **Форма для заявок** рекламодателей с автоматическим сохранением
- 📊 **Информация о блогере** со статистикой каналов и примерами работ  
- 🤖 **AI-ассистент** на базе Perplexity API для ответов на вопросы
- 📧 **Email уведомления** о новых заявках
- 💾 **Сохранение данных** в CSV файлы и опционально Google Sheets
- 🔄 **24/7 работа** на сервере

## Структура проекта

```
blogger_bot/
├── bot.py                 # Основной файл бота
├── config.py             # Конфигурация
├── handlers/             # Обработчики команд
│   ├── start.py          # Стартовое меню
│   ├── proposal.py       # Обработка заявок
│   ├── info.py          # Информация о блогере
│   └── assistant.py      # AI-ассистент
├── utils/               # Утилиты
│   ├── database.py      # Работа с данными
│   ├── email_sender.py  # Отправка email
│   └── perplexity_api.py # Интеграция с AI
├── static/              # Медиафайлы
├── data/               # Данные (CSV файлы)
└── docker/            # Docker конфигурация
```

## Быстрый старт

### 1. Подготовка

Клонируйте репозиторий и перейдите в папку:
```bash
git clone <repository>
cd blogger_bot
```

### 2. Настройка окружения

Скопируйте файл с примером переменных окружения:
```bash
cp .env.example .env
```

Заполните `.env` файл своими данными:

```env
# ОБЯЗАТЕЛЬНЫЕ ПАРАМЕТРЫ
BOT_TOKEN=your_telegram_bot_token_here
PERPLEXITY_API_KEY=your_perplexity_api_key_here

# ИНФОРМАЦИЯ О БЛОГЕРЕ
BLOGGER_NAME=Ваше имя
BLOGGER_BIO=Краткое описание деятельности

# EMAIL (опционально)
EMAIL_USER=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
ADMIN_EMAIL=admin@domain.com

# TELEGRAM АДМИНА (опционально)
ADMIN_CHAT_ID=123456789
```

### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 4. Подготовка медиафайлов

Поместите ваши изображения в соответствующие папки:
- `static/images/welcome_banner.jpg` - баннер приветствия
- `static/images/blogger_photo.jpg` - фото блогера  
- `static/statistics/` - скриншоты статистики

### 5. Запуск бота

```bash
python bot.py
```

## Docker развертывание

### Локальный запуск с Docker

```bash
# Сборка образа
docker build -t blogger-bot .

# Запуск контейнера
docker run -d --name blogger-bot --env-file .env blogger-bot
```

### Использование Docker Compose

```bash
# Запуск всех сервисов
docker-compose up -d

# Просмотр логов
docker-compose logs -f

# Остановка
docker-compose down
```

## Настройка на VPS

### 1. Подключение к серверу

```bash
ssh root@your_server_ip
```

### 2. Установка Docker

```bash
# Ubuntu/Debian
curl -fsSL https://get.docker.com -o get-docker.sh
sh get-docker.sh

# Установка Docker Compose
curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
chmod +x /usr/local/bin/docker-compose
```

### 3. Развертывание бота

```bash
# Клонирование проекта
git clone <repository>
cd blogger_bot

# Настройка переменных окружения
cp .env.example .env
nano .env

# Запуск бота
docker-compose up -d
```

### 4. Автозапуск при перезагрузке

Создайте systemd сервис:

```bash
sudo nano /etc/systemd/system/blogger-bot.service
```

Содержимое файла:
```ini
[Unit]
Description=Blogger Telegram Bot
After=docker.service
Requires=docker.service

[Service]
Type=oneshot
RemainAfterExit=yes
WorkingDirectory=/path/to/blogger_bot
ExecStart=/usr/local/bin/docker-compose up -d
ExecStop=/usr/local/bin/docker-compose down
TimeoutStartSec=0

[Install]
WantedBy=multi-user.target
```

Активация сервиса:
```bash
sudo systemctl enable blogger-bot.service
sudo systemctl start blogger-bot.service
```

## Получение API ключей

### Telegram Bot Token

1. Найдите @BotFather в Telegram
2. Отправьте команду `/newbot`
3. Следуйте инструкциям для создания бота
4. Скопируйте полученный токен

### Perplexity API Key

1. Зарегистрируйтесь на [perplexity.ai](https://www.perplexity.ai/)
2. Перейдите в раздел API
3. Создайте новый API ключ
4. Скопируйте ключ в переменные окружения

### Email настройки (Gmail)

1. Включите двухфакторную аутентификацию в Google аккаунте
2. Создайте пароль приложения:
   - Google Account → Security → App passwords
   - Выберите "Mail" и "Other"
   - Скопируйте сгенерированный пароль

### ID чата для уведомлений

Узнайте ваш Telegram ID:
1. Напишите боту @userinfobot
2. Скопируйте ваш ID

## Дополнительные настройки

### Google Sheets интеграция

1. Создайте проект в [Google Cloud Console](https://console.cloud.google.com/)
2. Включите Google Sheets API
3. Создайте Service Account ключ
4. Скачайте JSON файл с credentials
5. Укажите путь к файлу в `GOOGLE_SHEETS_CREDENTIALS`

### Логирование

Логи сохраняются в файле `bot.log` и выводятся в консоль.

Уровни логирования:
- INFO: Основные события
- ERROR: Ошибки выполнения
- WARNING: Предупреждения

### Бэкапы данных

Регулярно создавайте резервные копии папки `data/`:

```bash
# Создание бэкапа
tar -czf backup_$(date +%Y%m%d).tar.gz data/

# Автоматический бэкап (добавьте в crontab)
0 2 * * * cd /path/to/blogger_bot && tar -czf backup_$(date +\%Y\%m\%d).tar.gz data/
```

## Мониторинг

### Проверка статуса

```bash
# Статус контейнера
docker ps

# Логи бота
docker-compose logs -f blogger-bot

# Использование ресурсов
docker stats
```

### Проблемы и решения

**Бот не отвечает:**
- Проверьте логи: `docker-compose logs`
- Убедитесь что токен корректен
- Проверьте интернет соединение

**Ошибки API:**
- Проверьте лимиты Perplexity API
- Убедитесь что ключ действителен

**Проблемы с email:**
- Проверьте настройки SMTP
- Убедитесь что используете пароль приложения

## Кастомизация

### Изменение текстов

Тексты находятся в файлах handlers/:
- `start.py` - приветствие и меню
- `info.py` - информация о блогере
- `assistant.py` - тексты ассистента

### Добавление функций

1. Создайте новый обработчик в `handlers/`
2. Добавьте роутер в `bot.py`
3. При необходимости обновите клавиатуры

### Изменение дизайна

- Замените изображения в `static/`
- Обновите тексты в обработчиках
- Измените эмодзи и форматирование

## Безопасность

- Не публикуйте `.env` файл
- Регулярно обновляйте зависимости
- Используйте HTTPS для webhook (если применимо)
- Ограничьте доступ к серверу

## Поддержка

При возникновении вопросов:
1. Проверьте логи бота
2. Убедитесь в корректности настроек
3. Проверьте статус внешних сервисов

## Лицензия

MIT License - см. файл LICENSE для деталей.
