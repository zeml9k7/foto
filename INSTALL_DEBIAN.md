# 🐧 Установка на Debian (VMware)

## Предварительные требования

- Debian 10+ или Ubuntu 18+
- Python 3.8+
- Интернет соединение
- Root доступ или sudo права

## 1. Обновление системы

```bash
sudo apt update && sudo apt upgrade -y
```

## 2. Установка Python и зависимостей

```bash
# Установка Python и pip
sudo apt install python3 python3-pip python3-venv python3-dev -y

# Установка системных зависимостей для PIL
sudo apt install libjpeg-dev zlib1g-dev libpng-dev -y
```

## 3. Клонирование проекта

```bash
# Переходим в домашнюю директорию
cd ~

# Клонируем проект (замените на ваш репозиторий)
git clone <your-repo-url> foto
cd foto
```

## 4. Настройка виртуального окружения

```bash
# Создание виртуального окружения
python3 -m venv venv

# Активация виртуального окружения
source venv/bin/activate

# Обновление pip
pip install --upgrade pip

# Установка зависимостей
pip install -r requirements.txt
```

## 5. Настройка конфигурации

```bash
# Копирование файла конфигурации
cp config.env.example .env

# Редактирование конфигурации
nano .env
```

Заполните файл `.env` вашими токенами:

```env
BOT_TOKEN=your_telegram_bot_token
REPLICATE_API_TOKEN=your_replicate_token
IMGBB_API_KEY=your_imgbb_key
```

## 6. Тестовый запуск

```bash
# Активация виртуального окружения
source venv/bin/activate

# Запуск бота
python main.py
```

Если все работает корректно, остановите бота (Ctrl+C) и переходите к настройке автозапуска.

## 7. Настройка автозапуска (systemd)

### 7.1 Создание systemd сервиса

```bash
# Копирование файла сервиса
sudo cp telegram-bot.service /etc/systemd/system/

# Редактирование путей в сервисе
sudo nano /etc/systemd/system/telegram-bot.service
```

Измените пути в файле сервиса:
- `WorkingDirectory=/home/username/foto` (замените на ваш путь)
- `Environment=PATH=/home/username/foto/venv/bin`
- `ExecStart=/home/username/foto/venv/bin/python /home/username/foto/main.py`

### 7.2 Активация сервиса

```bash
# Перезагрузка systemd
sudo systemctl daemon-reload

# Включение автозапуска
sudo systemctl enable telegram-bot

# Запуск сервиса
sudo systemctl start telegram-bot

# Проверка статуса
sudo systemctl status telegram-bot
```

## 8. Управление сервисом

```bash
# Запуск
sudo systemctl start telegram-bot

# Остановка
sudo systemctl stop telegram-bot

# Перезапуск
sudo systemctl restart telegram-bot

# Просмотр логов
sudo journalctl -u telegram-bot -f

# Отключение автозапуска
sudo systemctl disable telegram-bot
```

## 9. Мониторинг

### Просмотр логов

```bash
# Логи systemd
sudo journalctl -u telegram-bot -f

# Логи приложения
tail -f bot.log
```

### Проверка статуса

```bash
# Статус сервиса
sudo systemctl status telegram-bot

# Проверка процессов
ps aux | grep python
```

## 10. Обновление бота

```bash
# Остановка сервиса
sudo systemctl stop telegram-bot

# Переход в директорию проекта
cd ~/foto

# Активация виртуального окружения
source venv/bin/activate

# Обновление кода (если используете git)
git pull

# Обновление зависимостей
pip install -r requirements.txt

# Запуск сервиса
sudo systemctl start telegram-bot
```

## 11. Устранение неполадок

### Бот не запускается

```bash
# Проверка логов
sudo journalctl -u telegram-bot -n 50

# Проверка конфигурации
cat .env

# Тестовый запуск
cd ~/foto
source venv/bin/activate
python main.py
```

### Проблемы с правами доступа

```bash
# Установка правильных прав
sudo chown -R $USER:$USER ~/foto
chmod +x ~/foto/start_bot.sh
```

### Проблемы с сетью

```bash
# Проверка интернет соединения
ping google.com

# Проверка DNS
nslookup api.telegram.org
```

## 12. Безопасность

### Настройка файрвола (если используется)

```bash
# Разрешение исходящих соединений (обычно уже разрешено)
sudo ufw allow out 443
sudo ufw allow out 80
```

### Ограничение доступа к файлам

```bash
# Установка правильных прав на конфигурацию
chmod 600 .env
```

## 13. Резервное копирование

```bash
# Создание резервной копии
tar -czf telegram-bot-backup-$(date +%Y%m%d).tar.gz ~/foto

# Восстановление из резервной копии
tar -xzf telegram-bot-backup-YYYYMMDD.tar.gz
```

## 14. Производительность

### Мониторинг ресурсов

```bash
# Использование CPU и памяти
htop

# Использование диска
df -h

# Сетевые соединения
netstat -tulpn
```

### Оптимизация

- Увеличьте лимиты в `utils.py` если нужно
- Настройте ротацию логов
- Рассмотрите использование nginx для проксирования (если нужно)

## Поддержка

При возникновении проблем:
1. Проверьте логи: `sudo journalctl -u telegram-bot -f`
2. Проверьте конфигурацию: `cat .env`
3. Проверьте статус сервиса: `sudo systemctl status telegram-bot`
4. Создайте issue в репозитории проекта
