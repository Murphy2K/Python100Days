from data import question_data
from question_model import Question
from quiz_brain import QuizBrain

question_bank = []
for question in question_data["results"]:
    question_text = question["question"]
    question_answer = question["correct_answer"]
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)
# Loo mälumängu objekt ja anna talle küsimused ette
quiz = QuizBrain(question_bank)

# Kontrolliks võid proovida printida esimest küsimust läbi quiz objekti:
quiz = QuizBrain(question_bank)

# Tsükkel kestab seni, kuni still_has_questions() tagastab True
while quiz.still_has_questions():
    quiz.next_question()


print("Said mängu läbi!")
print(f"Sinu lõpplik punkti skoos on: {quiz.punktid}/{len(question_bank)}")
