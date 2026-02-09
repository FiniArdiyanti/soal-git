class Calculator:
 def add(self, fini, b):
   return fini + b
 def subtract(self, fini, b):
   return fini - b
 def multiply(self, fini, b):
   return fini * b
 def divide(self, fini, b):
   return fini / b
 def modulo(self, fini, b):
   return fini % b
 def power(self, fini, b):
   return fini ** b

if __name__ == "__main__":
 calc = Calculator()
 print("Addition: ", calc.add(10, 5))
 print("Subtraction: ", calc.subtract(10, 5))
 print("Multiplication: ", calc.multiply(10, 5))
 print("Division: ", calc.divide(10, 5))
 print("Modulo: ", calc.modulo(10, 5))
 print("Power: ", calc.power(10, 5))