# 🤖 Telegram Photo Animation Bot / Бот для анимации фото

## English

### Description
This is an **asynchronous Telegram bot** for animating photos (face animation, talking head, etc). The bot is designed to work with AI models like SadTalker or FOMM. 

> **⚠️ Note:** As of 2024, there are **no free public APIs for face animation/video generation**. All major services (Replicate, D-ID, DeepAI, etc.) require payment. The recommended way is to run SadTalker or FOMM locally on your own machine (with a GPU).

### Features
- Accepts photos from users in Telegram
- (Optionally) Animates faces using AI models (SadTalker, FOMM)
- Sends back the animated video (if available)
- Asynchronous, scalable, easy to deploy

### Installation
1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd foto
   ```
2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/Mac
   # or
   venv\Scripts\activate    # Windows
   ```
3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Configure environment variables:**
   - Copy `config.env.example` to `.env` and fill in your tokens:
     ```env
     BOT_TOKEN=your_telegram_bot_token
     REPLICATE_API_TOKEN=your_replicate_token (if using Replicate)
     IMGBB_API_KEY=your_imgbb_key
     ```

### Usage
- Start the bot:
  ```bash
  python main.py
  ```
- Send a photo to the bot in Telegram.
- If you have a local SadTalker/FOMM setup, integrate it in the code to process the photo and return the animated video.

### Local Animation (Recommended)
- [SadTalker GitHub](https://github.com/OpenTalker/SadTalker)
- [FOMM GitHub](https://github.com/AliaksandrSiarohin/first-order-model)
- See instructions in the repo for local setup.

### Why not Replicate/D-ID/DeepAI?
- All major cloud APIs for face animation are **paid** (require credits or subscription).
- Free online demos exist, but do not provide API access.
- For a truly free solution, run the models locally.

---

## Русский

### Описание
Это **асинхронный Telegram-бот** для анимации фотографий (оживление лиц, говорящие головы и т.д.). Бот рассчитан на работу с AI-моделями SadTalker или FOMM.

> **⚠️ Важно:** На 2024 год **нет бесплатных публичных API для анимации лиц/фото**. Все крупные сервисы (Replicate, D-ID, DeepAI и др.) требуют оплату. Рекомендуется запускать SadTalker или FOMM локально на своем компьютере (с видеокартой).

### Возможности
- Принимает фото от пользователей в Telegram
- (Опционально) Оживляет лица с помощью AI-моделей (SadTalker, FOMM)
- Отправляет анимированное видео (если доступно)
- Асинхронный, масштабируемый, легко разворачивается

### Установка
1. **Клонируйте репозиторий:**
   ```bash
   git clone <your-repo-url>
   cd foto
   ```
2. **Создайте и активируйте виртуальное окружение:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # Linux/Mac
   # или
   venv\Scripts\activate    # Windows
   ```
3. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```
4. **Настройте переменные окружения:**
   - Скопируйте `config.env.example` в `.env` и заполните токены:
     ```env
     BOT_TOKEN=ваш_токен_от_ботфазера
     REPLICATE_API_TOKEN=ваш_токен_от_replicate (если используете Replicate)
     IMGBB_API_KEY=ваш_ключ_от_imgbb
     ```

### Использование
- Запустите бота:
  ```bash
  python main.py
  ```
- Отправьте фото боту в Telegram.
- Если у вас есть локальный SadTalker/FOMM, интегрируйте его в код для обработки фото и отправки анимированного видео.

### Локальная анимация (рекомендуется)
- [SadTalker GitHub](https://github.com/OpenTalker/SadTalker)
- [FOMM GitHub](https://github.com/AliaksandrSiarohin/first-order-model)
- Смотрите инструкции в репозиториях для локального запуска.

### Почему не Replicate/D-ID/DeepAI?
- Все крупные облачные API для анимации лиц — **платные** (требуют кредиты или подписку).
- Бесплатные онлайн-демо существуют, но не дают API.
- Для полностью бесплатного решения запускайте модели локально.
