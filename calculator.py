class Calculator:
    def __init__(self, op1: float, op2: float):
       self.op1 = op1
       self.op2 = op2

    def add(self):
        return self.op1 + self.op2

    def substract(self):
        return self.op1 - self.op2

    def multiply(self):
        return self.op1 * self.op2

    def divide(self):
        try:
            return self.op1 / self.op2
        except ZeroDivisionError:
            return None

def main(): # pragma: no cover
    test = Calculator(5, 0)
    print(f"Add {test.add()}")
    print(f"Substract {test.substract()}")
    print(f"Multiply {test.multiply()}")
    print(f"divide {test.divide()}")

if __name__=="__main__": # pragma: no cover
    main()


