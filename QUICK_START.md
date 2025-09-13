# 🚀 Быстрый запуск Telegram бота

## Для Debian (VMware)

### 1. Установка зависимостей
```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv -y
```

### 2. Клонирование и настройка
```bash
cd ~
git clone <your-repo-url> foto
cd foto
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Настройка токенов
```bash
cp config.env.example .env
nano .env
```

Заполните токены в файле `.env`:
- `BOT_TOKEN` - от @BotFather
- `REPLICATE_API_TOKEN` - от replicate.com
- `IMGBB_API_KEY` - от api.imgbb.com

### 4. Запуск
```bash
# Простой запуск
python main.py

# Или через скрипт
chmod +x start_bot.sh
./start_bot.sh
```

### 5. Автозапуск (опционально)
```bash
sudo cp telegram-bot.service /etc/systemd/system/
sudo nano /etc/systemd/system/telegram-bot.service  # Измените пути
sudo systemctl daemon-reload
sudo systemctl enable telegram-bot
sudo systemctl start telegram-bot
```

## Получение токенов

### Telegram Bot Token
1. Напишите [@BotFather](https://t.me/BotFather)
2. `/newbot` → следуйте инструкциям
3. Скопируйте токен

### Replicate API Token
1. [replicate.com](https://replicate.com) → регистрация
2. [API Tokens](https://replicate.com/account/api-tokens) → создать токен
3. Скопируйте токен

### ImgBB API Key
1. [imgbb.com](https://imgbb.com) → регистрация
2. [API](https://api.imgbb.com/) → получить ключ
3. Скопируйте ключ

## Использование

1. Найдите бота в Telegram
2. `/start` - начать работу
3. Отправьте фото
4. Ждите результат (1-3 минуты)

## Управление

```bash
# Статус (если используете systemd)
sudo systemctl status telegram-bot

# Логи
sudo journalctl -u telegram-bot -f

# Остановка
sudo systemctl stop telegram-bot

# Запуск
sudo systemctl start telegram-bot
```

## Проблемы?

1. Проверьте токены в `.env`
2. Проверьте интернет соединение
3. Посмотрите логи: `tail -f bot.log`
4. Перезапустите бота
