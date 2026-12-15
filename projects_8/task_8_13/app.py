import os
from io import BytesIO

import matplotlib
import pandas as pd
from flask import Flask, jsonify, render_template, request, send_file
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError, SQLAlchemyError
from werkzeug.exceptions import InternalServerError, NotFound

matplotlib.use("Agg")
import matplotlib.pyplot as plt

app = Flask(__name__)
ENGINE = create_engine(os.getenv(
    "DATABASE_URL", "postgresql+psycopg2://postgres:student@127.0.0.1:5435/student_task"
), connect_args={"connect_timeout": 5})


def load_grades():
    return pd.read_sql("""
        SELECT enrollments.grade, courses.course_name
        FROM enrollments
        JOIN courses ON enrollments.course_id = courses.course_id
        WHERE enrollments.grade IS NOT NULL
    """, ENGINE)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/test")
def test():
    return jsonify({"ok": True})


@app.get("/api/value/<metric>")
def value(metric):
    data = load_grades()
    if data.empty:
        return jsonify(error="В базе нет оценок."), 404

    grades = data["grade"]
    if metric == "mean":
        return jsonify(label="Средний балл", value=round(float(grades.mean()), 2))
    if metric == "median":
        return jsonify(label="Медиана", value=round(float(grades.median()), 2))
    if metric == "grades":
        return jsonify(label="Количество оценок", value=len(grades))
    return jsonify(error="Неизвестная метрика."), 404


@app.get("/api/chart/<kind>")
def chart(kind):
    if kind not in ("histogram", "bar"):
        return jsonify(error="Неизвестный график."), 404

    data = load_grades()
    if data.empty:
        return jsonify(error="В базе нет оценок."), 404

    grades = data["grade"]
    mean = round(float(grades.mean()), 2)
    median = round(float(grades.median()), 2)
    fig, ax = plt.subplots(figsize=(7, 4))
    if kind == "histogram":
        ax.hist(grades, bins=10, color="steelblue", edgecolor="white")
        ax.axvline(mean, color="darkred", linestyle="--", label=f"Среднее: {mean:.2f}")
        ax.set_title("Распределение оценок")
        ax.set_xlabel("Оценка")
        ax.set_ylabel("Количество")
    else:
        means = data.groupby("course_name")["grade"].mean()
        ax.bar(means.index, means.values, color="seagreen")
        ax.axhline(median, color="darkred", linestyle="--", label=f"Общая медиана: {median:.2f}")
        ax.set_title("Средний балл по курсам")
        ax.set_ylabel("Средний балл")
        ax.tick_params(axis="x", labelrotation=25)
    ax.legend()
    fig.tight_layout()

    image = BytesIO()
    fig.savefig(image, format="png")
    plt.close(fig)
    image.seek(0)
    return send_file(image, mimetype="image/png")


@app.errorhandler(SQLAlchemyError)
@app.errorhandler(pd.errors.DatabaseError)
def database_error(error):
    if isinstance(error.__cause__, SQLAlchemyError):
        error = error.__cause__
    original = getattr(error, "orig", None)
    code = getattr(original, "pgcode", None)
    detail = str(original).lower()
    if code == "28P01" or "password" in detail or "парол" in detail:
        return jsonify(error="PostgreSQL не принял пароль. Проверьте пароль подключения в DBeaver."), 503
    if code == "3D000" or ("database" in detail and "does not exist" in detail):
        return jsonify(error=f"База {ENGINE.url.database} не найдена. Проверьте подключение из Task 5."), 503
    if code in ("42P01", "42703"):
        return jsonify(error="Проверьте таблицы courses и enrollments и их столбцы в базе из Task 5."), 500
    if isinstance(error, OperationalError):
        return jsonify(error=f"Не удалось подключиться к PostgreSQL на {ENGINE.url.host}:{ENGINE.url.port}. Проверьте контейнер и его порт."), 503
    app.logger.exception("Ошибка SQL")
    return jsonify(error="Ошибка запроса к PostgreSQL. Подробности в терминале Flask."), 500


@app.errorhandler(UnicodeDecodeError)
def database_encoding_error(error):
    app.logger.exception("Ошибка декодирования ответа")
    return jsonify(error=f"Не удалось прочитать ответ PostgreSQL. Проверьте подключение {ENGINE.url.host}:{ENGINE.url.port} в DBeaver."), 503


@app.errorhandler(404)
@app.errorhandler(500)
def api_error(error):
    if not request.path.startswith("/api/"):
        return error
    if isinstance(error, NotFound):
        return jsonify(error="Адрес запроса не найден. Обновите страницу через Ctrl+F5."), 404
    if isinstance(error, InternalServerError):
        return jsonify(error="Ошибка сервера. Подробности в терминале Flask."), 500
    return error


if __name__ == "__main__":
    app.run()
