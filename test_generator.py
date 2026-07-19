from src.database import load_data
from src.generator import generate_quiz

load_data()

quiz = generate_quiz(
    "Football",
    "Easy"
)

print(quiz)