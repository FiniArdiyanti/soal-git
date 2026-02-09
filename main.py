class Calculator:
 def add(self, a_zita, b_zita):
   return a_zita + b_zita
 def subtract(self, a_zita, b_zita):
   return a_zita - b_zita
 def multiply(self, a_zita, b_zita):
   return a_zita * b_zita
 def divide(self, a_zita, b_zita):
   return a_zita / b_zita
 def modulo(self, a_zita, b_zita):
   return a_zita % b_zita
 def power(self, a_zita, b_zita):
   return a_zita ** b_zita

if __name__ == "__main__":
 calc = Calculator()
 print("Addition: ", calc.add(10, 5))
 print("Subtraction: ", calc.subtract(10, 5))
 print("Multiplication: ", calc.multiply(10, 5))
 print("Division: ", calc.divide(10, 5))
 print("Modulo: ", calc.modulo(10, 5))
 print("Power: ", calc.power(10, 5))