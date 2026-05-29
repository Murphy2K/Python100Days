from question_model import Question
from data import question_data

question_bank=[]

# 2. Käime läbi iga andmeobjekti 'question_data' nimekirjas
for question in question_data:
    # Võtame sõnastikust teksti ja vastuse
    # Märkus: Kontrolli, kas sinu data.py kasutab võtmeid "text" ja "answer"
    q_text = question["text"]
    q_answer = question["answer"]

    # 3. Loome uue Question objekti nendest andmetest
    new_question = Question(q_text, q_answer)

    # 4. Lisame loodud objekti meie question_bank nimekirja
    question_bank.append(new_question)

# Kontrolliks võid printida nimekirja pikkuse
print(question_bank[0].answer)