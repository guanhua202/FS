# class User:
# 	def say_hello():
# 		return 1 + 2

# print(User.say_hello())

# class Calculator:
# 	def plus():
# 		return "Сложение"

# 	def minus():
# 		return "Вычитание"

# calculator = Calculator()

# print(calculator.plus())

# class TrafficLight:
#     def red_signal(self):
#         return "Красный" # , self.yellow_signal(), self.green_signal()
    
#     def yellow_signal(self):
#         return "Желтый" #, self.green_signal(), self.red_signal()
    
#     def green_signal(self):
#         return "Зеленый" #, self.red_signal(), self.yellow_signal()

# sfetovor = TrafficLight()

# # red = TrafficLight()
# # yellow = TrafficLight()
# # green = TrafficLight()

# print(sfetovor.red_signal(), sfetovor.yellow_signal(), sfetovor.green_signal())


class Cat:
    def __init__(self, state):
        self.state = "спит"
        
    def get_state(self):
        return self.state
    
cat = Cat('')

print(cat.get_state())

# import random

# attack1 = random.randint(1, 5)
# player1 = [100, attack1]

# attack2 = random.randint(1, 5)
# player2 = [100, attack2]