class Calculator:
 def add(self, bigel, b):
   return bigel + b
 def subtract(self, bigel, b):
   return bigel - b
 def multiply(self, bigel, b):
   return bigel * b
 def divide(self, bigel, b):
   return bigel / b
 def modulo(self, bigel, b):
   return bigel % b
 def power(self, bigel, b):
   return bigel ** b

if __name__ == "__main__":
 calc = Calculator()
 print("Addition: ", calc.add(10, 5))
 print("Subtraction: ", calc.subtract(10, 5))
 print("Multiplication: ", calc.multiply(10, 5))
 print("Division: ", calc.divide(10, 5))
 print("Modulo: ", calc.modulo(10, 5))
 print("Power: ", calc.power(10, 5))