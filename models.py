from pydantic import BaseModel, Field, field_validator
import re

# Задание 1.3: Модель для калькулятора
class CalculationInput(BaseModel):
    num1: float
    num2: float

# Задание 1.4: Модель Пользователя (для GET /users)
class User(BaseModel):
    name: str
    id: int

# Задание 1.5: Модель Пользователя (для POST /user с возрастом)
class UserAge(BaseModel):
    name: str
    age: int

# Задание 2.1 и 2.2: Модель Отзыва с валидацией
class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator('message')
    def check_forbidden_words(cls, v):
        forbidden_words = ['кринж', 'рофл', 'вайб']
        for word in forbidden_words:
            if re.search(word, v, re.IGNORECASE):
                raise ValueError('Использование недопустимых слов')
        return v