from calculator import Calculator

class Tests:
    def test_add(self):
        calc = Calculator(3.53, 4.74)
        assert calc.add() == 8.27

    def test_substract(self):
        calc = Calculator(333, 474)
        assert calc.substract() == -141

    def test_multiply(self):
        calc = Calculator(3,7)
        assert calc.multiply() == 21

    def test_divide(self):
        calc = Calculator(40, 4)
        assert calc.divide() == 10

    def test_cannotDivideByZero(self):
        calc = Calculator(9, 0)
        assert calc.divide() == None


