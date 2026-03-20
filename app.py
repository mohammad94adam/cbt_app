from flask import Flask, render_template, request
from models import Question, Quiz

app = Flask(__name__)

quiz = Quiz()
