from abc import ABC , abstractmethod
import string
import random


class PasswordGeneratorAbstract(ABC):

    @abstractmethod
    def generate_password(self , length=9):
        pass




class NumericPasswordGenerator(PasswordGeneratorAbstract):
    letter = string.digits
    def generate_password(self, length=9):
        return "".join(str(random.choice(self.letter))for _ in range(length))


class LetterPasswordGenerator(PasswordGeneratorAbstract):
    letter = string.ascii_letters
    def generate_password(self, length=9):
        return "".join(str(random.choice(self.letter))for _ in range(length))




class MixedPasswordGenerator(PasswordGeneratorAbstract):
    letter = string.ascii_letters + string.digits
    def generate_password(self, length=9):
            return "".join(str(random.choice(self.letter))for _ in range(length))

    
    




generator = MixedPasswordGenerator()
print (generator.generate_password())





























        

