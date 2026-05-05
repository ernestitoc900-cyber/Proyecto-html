import random

class Adivina:
    def __init__(self, num: int):
        self.num = num
    
    def numero_adivinado(self):
        numero_random = random.randint(1,10)
        return [self.num == numero_random, numero_random]
    
       