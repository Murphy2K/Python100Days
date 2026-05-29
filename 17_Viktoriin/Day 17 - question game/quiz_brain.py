class QuizBrain:
    def __init__(self, q_list):
        self.question_number = 0
        self.question_list = q_list
        self.punktid = 0

    def still_has_questions(self):
        # Kontrollime, kas praegune number on väiksem kui nimekirja pikkus
        return self.question_number < len(self.question_list)

    def next_question(self):
        # Võtame praeguse küsimuse objekti nimekirjast
        current_question = self.question_list[self.question_number]
        # Suurendame numbrit kohe, et ekraanil kuvataks "Q.1", mitte "Q.0"
        self.question_number += 1
        # Küsitakse kasutajalt sisendit
        user_answer = input(
            f"Q.{self.question_number}: {current_question.text} (True/False): "
        )

    def check_answer(self, user_answer, correct_answer):
        if user_answer.lower() == correct_answer.lower():
            print("Õige!")
            self.punktid += 1

        else:
            print("Vale.")
        print(f"Õige vastus oli {correct_answer}.")
        print(f"Punkti skoor on: {self.punktid}/{self.question_number}")
