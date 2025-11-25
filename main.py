import random
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Главная</h1>
    <p><a href="/random_fact">Факт</a></p>
    <p><a href="/secret">Секрет</a></p>
    """

@app.route("/random_fact")
def random_fact():
    return """
    <h1>Факт</h1>
    <p>У улиток есть 14 000 зубов!</p>
    <a href="/">Домой</a>
    """

@app.route("/secret")
def secret():
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()"
    password = ''.join(random.choice(chars) for _ in range(10))
    return f"""
    <h1>Тайная страница!</h1>
    <p>Твой пароль: <strong>{password}</strong></p>
    <a href="/">Домой</a>
    """

if __name__ == "__main__":
    app.run(debug=True)