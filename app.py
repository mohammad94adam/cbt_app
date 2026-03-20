from flask import Flask, render_template, request
from models import Question, Quiz

app = Flask(__name__)

quiz = Quiz()

quiz.add_question(Question(
    "What is the capital of Nigeria?",
    ["Abuja", "Lagos", "Kano", "Ibadan"],
    "Abuja"
))

quiz.add_question(Question(
    "2 + 2 = ?",
    ["3", "4", "5", "6"],
    "4"
))

quiz.add_question(Question(
    "Which language is used for web apps?",
    ["Python", "HTML", "JavaScript", "All of the above"],
    "All of the above"
))

@app.route('/')
def index():
    return render_template('index.html')