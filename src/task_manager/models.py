"""
Модель задачи для менеджера задач
"""

from datetime import datetime
from dataclasses import dataclass, field
from typing import Optional

@dataclass
class Task:
    """Класс задачи с минимальными полями"""
    
    # Обязательные поля
    title: str
    description: Optional[str] = None
    status: str = "todo"  # todo, in_progress, done
    created_at: datetime = field(default_factory=datetime.now)
    id: Optional[int] = None
    
    def __str__(self) -> str:
        """Строковое представление задачи"""
        return f"Задача {self.id}: {self.title} ({self.status})"