"""
Simple utilities module for voltagent-employs-now
Namespace: -ping (soft-fork convention respected)
"""

import logging
from typing import Any, Dict, List, Optional
from datetime import datetime


logger = logging.getLogger(__name__)


class UtilityBase:
    """Base utility class for common operations"""
    
    def __init__(self):
        self.created_at = datetime.now()
        logger.info(f"Initialized {self.__class__.__name__}")


class DataProcessor(UtilityBase):
    """Process and transform data structures"""  
    @staticmethod
    def flatten_dict(d: Dict, parent_key: str = '', sep: str = '_') -> Dict:
        """Flatten nested dictionary"""
        items = []
        for k, v in d.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            if isinstance(v, dict):
                items.extend(DataProcessor.flatten_dict(v, new_key, sep=sep).items())
            else:
                items.append((new_key, v))
        return dict(items)
    
    @staticmethod
    def chunk_list(lst: List, chunk_size: int) -> List[List]:
        """Split list into chunks"""
        return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]


class Validator(UtilityBase):
    """Validation utilities"""
    
    @staticmethod
    def is_valid_email(email: str) -> bool:
        """Basic email validation"""
        return '@' in email and '.' in email.split('@')[1]
    
    @staticmethod
    def is_valid_url(url: str) -> bool:
        """Basic URL validation"""
        return url.startswith(('http://', 'https://'))


class Logger(UtilityBase):
    """Logging utilities"""
    
    @staticmethod
    def setup_logger(name: str, level: int = logging.INFO) -> logging.Logger:
        """Configure logger instance"""
        logger_instance = logging.getLogger(name)
        logger_instance.setLevel(level)
        
        handler = logging.StreamHandler()
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger_instance.addHandler(handler)
        
        return logger_instance


def ping_check(service_name: str = "default") -> Dict[str, Any]:
    """Health check ping (respects -ping namespace)"""
    return {
        "service": service_name,
        "status": "alive",
        "timestamp": datetime.now().isoformat()
    }


if __name__ == "__main__":
    logger = Logger.setup_logger(__name__)
    logger.info("Simple utils module initialized")
    logger.info(f"Health check: {ping_check('voltagent-employs-now')}")
