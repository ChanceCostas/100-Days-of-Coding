#class User:
    #def __init__(self, user_id, username):
        #self.id = user_id
        #self.username = username
        #self.followers = 0
        #self.following = 0

    #def follow(self, user):
        #user.followers += 1
        #self.following += 1


#user1 = User("001", "Chance")
#user2 = User("002", "Bob")
#user1.follow(user2)
#print(user1.followers)
#print(user1.following)
#print(user2.followers)
#print(user2.following)




from question_model import Question
from data import question_data
from quiz_brain import QuizBrain
while  self.questionnumber <= 12:
    question_bank = []
    for question in question_data:
        question_text = question["text"]
        question_answer = question["answer"]
        new_question = Question(q_text=question_text, q_answer=question_answer)
        question_bank.append(new_question)
    print(question_bank)
    quiz = QuizBrain(question_bank)
    quiz.next_question()

