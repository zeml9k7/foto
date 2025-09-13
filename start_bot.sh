#!/bin/bash

# Скрипт для запуска Telegram бота на Debian

echo "🤖 Запуск Telegram бота для оживления фотографий..."

# Проверяем наличие Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 не найден. Установите Python3:"
    echo "sudo apt update && sudo apt install python3 python3-pip python3-venv"
    exit 1
fi

# Проверяем наличие виртуального окружения
if [ ! -d "venv" ]; then
    echo "📦 Создание виртуального окружения..."
    python3 -m venv venv
fi

# Активируем виртуальное окружение
echo "🔧 Активация виртуального окружения..."
source venv/bin/activate

# Устанавливаем зависимости
echo "📚 Установка зависимостей..."
pip install -r requirements.txt

# Проверяем наличие файла конфигурации
if [ ! -f ".env" ]; then
    echo "⚠️  Файл .env не найден!"
    echo "📋 Скопируйте config.env.example в .env и заполните токены:"
    echo "cp config.env.example .env"
    echo "nano .env"
    exit 1
fi

# Проверяем наличие токенов
if ! grep -q "your_bot_token_here" .env; then
    echo "✅ Конфигурация найдена"
else
    echo "❌ Необходимо заполнить токены в файле .env"
    echo "Отредактируйте файл .env и добавьте ваши токены"
    exit 1
fi

# Запускаем бота
echo "🚀 Запуск бота..."
python main.py
