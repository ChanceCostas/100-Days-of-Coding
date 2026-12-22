class QuizBrain:
    def __init__(self, q_list):
        self.questionnumber = 0
        self.question_list = q_list
    def next_question(self):
        currentquestion = self.question_list[self.questionnumber]
        self.questionnumber += 1
        input(f"{self.questionnumber}: {currentquestion.text} True / False ")
    def still_has_question(self):
        if self.questionnumber <= 12:






















