import os
from io import BytesIO

import matplotlib
import pandas as pd
from flask import Flask, jsonify, render_template, send_file
from sqlalchemy import create_engine
from sqlalchemy.exc import SQLAlchemyError

matplotlib.use("Agg")
import matplotlib.pyplot as plt

app = Flask(__name__)
ENGINE = create_engine(os.getenv(
    "DATABASE_URL", "postgresql+psycopg2://postgres:student@localhost:5435/student_task"
))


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
def database_error(error):
    return jsonify(error="Не удалось получить данные из student_task."), 500


if __name__ == "__main__":
    app.run()
