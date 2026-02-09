class Calculator:
 def add(self, chandra, b):
   return chandra + b
 def subtract(self, chandra, b):
   return chandra - b
 def multiply(self, chandra, b):
   return chandra * b
 def divide(self, chandra, b):
   return chandra / b
 def modulo(self, chandra, b):
   return chandra % b
 def power(self, chandra, b):
   return chandra ** b

if __name__ == "__main__":
 calc = Calculator()
 print("Addition: ", calc.add(10, 5))
 print("Subtraction: ", calc.subtract(10, 5))
 print("Multiplication: ", calc.multiply(10, 5))
 print("Division: ", calc.divide(10, 5))
 print("Modulo: ", calc.modulo(10, 5))
 print("Power: ", calc.power(10, 5))