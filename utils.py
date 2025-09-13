import logging
import asyncio
from typing import Optional
import aiohttp
from aiogram.types import Message

# Настройка логирования
def setup_logging(log_level: str = "INFO", log_file: Optional[str] = None):
    """Настройка системы логирования"""
    
    log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    handlers = [logging.StreamHandler()]
    
    if log_file:
        handlers.append(logging.FileHandler(log_file, encoding='utf-8'))
    
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format=log_format,
        handlers=handlers
    )
    
    # Настройка логирования для внешних библиотек
    logging.getLogger('aiohttp').setLevel(logging.WARNING)
    logging.getLogger('aiogram').setLevel(logging.INFO)

class ErrorHandler:
    """Класс для обработки ошибок"""
    
    @staticmethod
    async def handle_api_error(error: Exception, message: Message, context: str = ""):
        """Обработка ошибок API"""
        logger = logging.getLogger(__name__)
        
        error_msg = f"API Error in {context}: {str(error)}"
        logger.error(error_msg)
        
        await message.answer(
            "❌ Произошла ошибка при обработке запроса. "
            "Попробуйте еще раз через несколько минут."
        )
    
    @staticmethod
    async def handle_network_error(error: Exception, message: Message, context: str = ""):
        """Обработка сетевых ошибок"""
        logger = logging.getLogger(__name__)
        
        error_msg = f"Network Error in {context}: {str(error)}"
        logger.error(error_msg)
        
        await message.answer(
            "🌐 Проблемы с интернет соединением. "
            "Проверьте подключение и попробуйте еще раз."
        )
    
    @staticmethod
    async def handle_processing_error(error: Exception, message: Message, context: str = ""):
        """Обработка ошибок обработки"""
        logger = logging.getLogger(__name__)
        
        error_msg = f"Processing Error in {context}: {str(error)}"
        logger.error(error_msg)
        
        await message.answer(
            "🔄 Ошибка при обработке изображения. "
            "Попробуйте другую фотографию."
        )

class RateLimiter:
    """Класс для ограничения частоты запросов"""
    
    def __init__(self, max_requests: int = 5, time_window: int = 60):
        self.max_requests = max_requests
        self.time_window = time_window
        self.user_requests = {}
    
    async def is_allowed(self, user_id: int) -> bool:
        """Проверяет, разрешен ли запрос пользователю"""
        current_time = asyncio.get_event_loop().time()
        
        if user_id not in self.user_requests:
            self.user_requests[user_id] = []
        
        # Удаляем старые запросы
        self.user_requests[user_id] = [
            req_time for req_time in self.user_requests[user_id]
            if current_time - req_time < self.time_window
        ]
        
        # Проверяем лимит
        if len(self.user_requests[user_id]) >= self.max_requests:
            return False
        
        # Добавляем текущий запрос
        self.user_requests[user_id].append(current_time)
        return True

class ImageValidator:
    """Класс для валидации изображений"""
    
    @staticmethod
    def validate_image_size(file_size: int, max_size: int = 10 * 1024 * 1024) -> bool:
        """Проверяет размер файла"""
        return file_size <= max_size
    
    @staticmethod
    def validate_image_format(file_path: str) -> bool:
        """Проверяет формат файла"""
        allowed_formats = ['.jpg', '.jpeg', '.png', '.webp']
        return any(file_path.lower().endswith(fmt) for fmt in allowed_formats)

class HealthChecker:
    """Класс для проверки состояния сервисов"""
    
    @staticmethod
    async def check_replicate_api(api_token: str) -> bool:
        """Проверяет доступность Replicate API"""
        try:
            headers = {"Authorization": f"Token {api_token}"}
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    "https://api.replicate.com/v1/account", 
                    headers=headers,
                    timeout=aiohttp.ClientTimeout(total=10)
                ) as response:
                    return response.status == 200
        except Exception:
            return False
    
    @staticmethod
    async def check_imgbb_api(api_key: str) -> bool:
        """Проверяет доступность ImgBB API"""
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(
                    f"https://api.imgbb.com/1/upload?key={api_key}",
                    timeout=aiohttp.ClientTimeout(total=10)
                ) as response:
                    return response.status in [200, 400]  # 400 тоже нормально для теста
        except Exception:
            return False

# Глобальные экземпляры
rate_limiter = RateLimiter(max_requests=3, time_window=300)  # 3 запроса в 5 минут
image_validator = ImageValidator()
error_handler = ErrorHandler()
health_checker = HealthChecker()
