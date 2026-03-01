from fastapi import FastAPI
from fastapi.responses import FileResponse
from models import CalculationInput, User, UserAge, Feedback

app = FastAPI()

feedbacks = []

# ---------------------------------------------------------
# Задание 1.1 и 1.2: Корневой URL возвращает HTML
# ---------------------------------------------------------
@app.get("/")
def read_root():
    return FileResponse("index.html")

# ---------------------------------------------------------
# Задание 1.3: Калькулятор (POST /calculate)
# ---------------------------------------------------------
@app.post("/calculate")
def calculate(data: CalculationInput):
    result = data.num1 + data.num2
    return {"result": result}

# ---------------------------------------------------------
# Задание 1.4: Получение данных пользователя (GET /users)
# ---------------------------------------------------------
@app.get("/users")
def get_user():
    user_data = User(name="Абдыхалыков Мырат", id=1)
    return user_data

# ---------------------------------------------------------
# Задание 1.5: Проверка совершеннолетия (POST /user)
# ---------------------------------------------------------
@app.post("/user")
def check_adult(user: UserAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

# ---------------------------------------------------------
# Задание 2.1 и 2.2: Отзывы (POST /feedback)
# ---------------------------------------------------------
@app.post("/feedback")
def add_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}