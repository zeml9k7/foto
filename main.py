import asyncio
import logging
import os
from typing import Optional
from io import BytesIO

import aiohttp
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message, BufferedInputFile
from aiogram.utils.keyboard import InlineKeyboardBuilder
from PIL import Image
import requests

# Загружаем переменные окружения из файла .env
def load_env_file():
    """Загружает переменные из файла .env"""
    try:
        with open('.env', 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip()
    except FileNotFoundError:
        print("Файл .env не найден!")
    except Exception as e:
        print(f"Ошибка загрузки .env: {e}")

load_env_file()

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Конфигурация
BOT_TOKEN = os.getenv('BOT_TOKEN')
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN не найден в переменных окружения")

# Инициализация бота и диспетчера
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# Словарь для хранения состояний пользователей
user_states = {}

class PhotoAnimator:
    """Класс для обработки и оживления фотографий"""
    
    def __init__(self):
        self.api_url = "https://api.replicate.com/v1/predictions"
        self.api_token = os.getenv('REPLICATE_API_TOKEN')
        
    async def animate_photo(self, photo_bytes: bytes) -> Optional[bytes]:
        """
        Оживляет фотографию используя API Replicate
        """
        try:
            # Загружаем изображение на временный хостинг
            upload_url = await self._upload_image(photo_bytes)
            if not upload_url:
                return None
                
            # Создаем запрос на оживление (SadTalker)
            payload = {
                "version": "cjwbw/sadtalker:a519cc0cfebaaeade068b23899165a11ec76aaa1d2b313d40d214f204ec957a3",
                "input": {
                    "source_image": upload_url,
                    "driven_audio": "https://replicate.delivery/pbxt/IkgWA4bLoXpk5NwVsfOBzHh7MswfNLTgtf44Qr2gdOTOWvSX/japanese.wav",
                    "use_enhancer": True
                }
            }
            
            headers = {
                "Authorization": f"Token {self.api_token}",
                "Content-Type": "application/json"
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.post(self.api_url, json=payload, headers=headers) as response:
                    if response.status != 201:
                        error_text = await response.text()
                        logger.error(f"Ошибка API Replicate: {response.status} - {error_text}")
                        return None
                    
                    result = await response.json()
                    prediction_id = result['id']
                    
                    # Ждем завершения обработки
                    return await self._wait_for_completion(prediction_id)
                    
        except Exception as e:
            logger.error(f"Ошибка при оживлении фото: {e}")
            return None
    
    async def _upload_image(self, photo_bytes: bytes) -> Optional[str]:
        """Загружает изображение на временный хостинг"""
        try:
            # Используем imgbb.com для загрузки изображения
            data = aiohttp.FormData()
            data.add_field('image', photo_bytes, filename='image.jpg', content_type='image/jpeg')
            data.add_field('key', os.getenv('IMGBB_API_KEY', 'your_imgbb_key_here'))
            
            async with aiohttp.ClientSession() as session:
                async with session.post('https://api.imgbb.com/1/upload', data=data) as response:
                    if response.status == 200:
                        result = await response.json()
                        return result['data']['url']
                    else:
                        logger.error(f"Ошибка загрузки изображения: {response.status}")
                        return None
        except Exception as e:
            logger.error(f"Ошибка загрузки изображения: {e}")
            return None
    
    async def _wait_for_completion(self, prediction_id: str) -> Optional[bytes]:
        """Ожидает завершения обработки и возвращает результат"""
        headers = {
            "Authorization": f"Token {self.api_token}",
            "Content-Type": "application/json"
        }
        
        max_attempts = 30  # Максимум 5 минут ожидания
        attempt = 0
        
        async with aiohttp.ClientSession() as session:
            while attempt < max_attempts:
                try:
                    async with session.get(f"{self.api_url}/{prediction_id}", 
                                         headers=headers) as response:
                        if response.status == 200:
                            result = await response.json()
                            status = result['status']
                            
                            if status == 'succeeded':
                                # Скачиваем результат
                                output_url = result['output']
                                async with session.get(output_url) as download_response:
                                    if download_response.status == 200:
                                        return await download_response.read()
                            elif status == 'failed':
                                logger.error("Обработка фото не удалась")
                                return None
                            else:
                                # Ждем 10 секунд перед следующей проверкой
                                await asyncio.sleep(10)
                                attempt += 1
                        else:
                            logger.error(f"Ошибка проверки статуса: {response.status}")
                            return None
                except Exception as e:
                    logger.error(f"Ошибка при проверке статуса: {e}")
                    return None
        
        logger.error("Превышено время ожидания обработки")
        return None

# Инициализация обработчика фото
photo_animator = PhotoAnimator()

@dp.message(Command("start"))
async def cmd_start(message: Message):
    """Обработчик команды /start"""
    welcome_text = """
🎬 Добро пожаловать в бот для оживления фотографий!

📸 Отправьте мне фотографию, и я оживлю её с помощью ИИ!

✨ Возможности:
• Оживление статичных фотографий
• Создание анимированных GIF
• Высокое качество обработки

Просто отправьте фото и ждите результат! ⏳
    """
    
    keyboard = InlineKeyboardBuilder()
    keyboard.button(text="ℹ️ Помощь", callback_data="help")
    keyboard.button(text="📸 Оживить фото", callback_data="animate")
    
    await message.answer(
        welcome_text,
        reply_markup=keyboard.as_markup()
    )

@dp.message(Command("help"))
async def cmd_help(message: Message):
    """Обработчик команды /help"""
    help_text = """
🔧 Как использовать бота:

1️⃣ Отправьте фотографию в чат
2️⃣ Дождитесь обработки (может занять 1-3 минуты)
3️⃣ Получите оживленную версию!

⚠️ Важно:
• Поддерживаются форматы: JPG, PNG, WEBP
• Максимальный размер: 10 МБ
• Для лучшего результата используйте четкие фотографии людей

❓ Если возникли проблемы, используйте команду /start
    """
    await message.answer(help_text)

@dp.callback_query(lambda c: c.data == "help")
async def callback_help(callback_query: types.CallbackQuery):
    """Обработчик кнопки помощи"""
    await cmd_help(callback_query.message)
    await callback_query.answer()

@dp.callback_query(lambda c: c.data == "animate")
async def callback_animate(callback_query: types.CallbackQuery):
    """Обработчик кнопки оживления"""
    await callback_query.message.answer("📸 Отправьте фотографию для оживления!")
    await callback_query.answer()

@dp.message(lambda message: message.photo)
async def handle_photo(message: Message):
    """Обработчик фотографий"""
    try:
        # Отправляем сообщение о начале обработки
        processing_msg = await message.answer("🔄 Обрабатываю ваше фото... Это может занять 1-3 минуты ⏳")
        
        # Получаем фото в максимальном качестве
        photo = message.photo[-1]
        file_info = await bot.get_file(photo.file_id)
        
        # Скачиваем фото
        photo_url = f"https://api.telegram.org/file/bot{BOT_TOKEN}/{file_info.file_path}"
        
        async with aiohttp.ClientSession() as session:
            async with session.get(photo_url) as response:
                if response.status == 200:
                    photo_bytes = await response.read()
                    
                    # Оживляем фото
                    animated_bytes = await photo_animator.animate_photo(photo_bytes)
                    
                    if animated_bytes:
                        # Отправляем результат
                        await processing_msg.delete()
                        
                        # Создаем файл для отправки
                        animated_file = BufferedInputFile(
                            animated_bytes,
                            filename="animated_photo.gif"
                        )
                        
                        await message.answer_animation(
                            animation=animated_file,
                            caption="✨ Ваше фото оживлено! 🎬"
                        )
                    else:
                        await processing_msg.edit_text(
                            "❌ К сожалению, не удалось оживить фото. Попробуйте другую фотографию."
                        )
                else:
                    await processing_msg.edit_text(
                        "❌ Ошибка при загрузке фото. Попробуйте еще раз."
                    )
                    
    except Exception as e:
        logger.error(f"Ошибка обработки фото: {e}")
        await message.answer(
            "❌ Произошла ошибка при обработке фото. Попробуйте еще раз."
        )

@dp.message()
async def handle_other_messages(message: Message):
    """Обработчик остальных сообщений"""
    await message.answer(
        "📸 Пожалуйста, отправьте фотографию для оживления!\n"
        "Используйте /help для получения справки."
    )

async def main():
    """Главная функция"""
    logger.info("Запуск бота...")
    
    try:
        # Удаляем webhook и запускаем polling
        await bot.delete_webhook(drop_pending_updates=True)
        logger.info("Бот запущен и готов к работе!")
        await dp.start_polling(bot)
    except Exception as e:
        logger.error(f"Ошибка запуска бота: {e}")
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())