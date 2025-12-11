class Calculator:
    def __init__(self, a, b):
        self.a = float(a)
        self.b = float(b)

    def operate(self, op):
        if op == "add":
            return self.a + self.b
        elif op == "sub":
            return self.a - self.b
        elif op == "mul":
            return self.a * self.b
        elif op == "div":
            if self.b == 0:
                return "Error: Division by zero"
            return self.a / self.b
        else:
            return "Invalid operation type"


def main():
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    op = input("Enter operation (add/sub/mul/div): ").strip().lower()

    calc = Calculator(a, b)
    result = calc.operate(op)
    print("Result:", result)


if __name__ == "__main__":
    main()
