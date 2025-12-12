from calculator.calculator import Calculator

class TestCalculator:
    def test_add(self):
        a = 4321
        b = 1234
        cal = Calculator()

        result = cal.add(a, b)

        expected = 5555
        assert result == expected
    def test_subtract(self):
        c = 12
        d = 6
        cal = Calculator()

        result = cal.subtract(c, d)
        
        expected = 6
        assert result == expected
    def test_multiply(self):
        e = 5
        f = 5
        cal = Calculator()

        result = cal.multiply(e, f)

        expected = 25
        assert result == expected

    def test_divide(self):
        g = 10
        h = 5
        cal = Calculator()

        result = cal.divide(g, h)
        
        expected = 2
        assert result == expected