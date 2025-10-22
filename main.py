class Calculator:
    def __init__(self, result: float=0.0):
        self.result = result
    def __init__(self):
        self.result: float = 0.0
        print("Calculator initialized. Result set to 0.0.")
    def add(self, a: float, b: float) -> float:
        self.result = a + b
        print(f"Operation: {a} + {b} = {self.result}. Stored.")
        return self.result
    def subtract(self, a: float, b: float) -> float:
        self.result = a - b
        print(f"Operation: {a} - {b} = {self.result}. Stored.")
        return self.result
    def multiply(self, a: float, b: float) -> float:
        self.result = a * b
        print(f"Operation: {a} * {b} = {self.result}. Stored.")
        return self.result
    def divide(self, a: float, b: float) -> float:
        if b == 0:
            print("Error: Attempted division by zero.")
            raise ValueError("Cannot divide by zero.")
        self.result = a / b
        print(f"Operation: {a} / {b} = {self.result}. Stored.")
        return self.result
    def getResult(self) -> float:
        print(f"Current result retrieved: {self.result}")
        return self.result
    def clear(self) -> None:
        self.result = 0.0
        print("Calculator state cleared. Result reset to 0.0.")

class CalculatorUI:
    def __init__(self, calculator: Calculator=None, 1=None):
        self.calculator = calculator
        self.1 = 1
    def __init__(self):
        self.calculator: Calculator = Calculator()
        self.running: bool = True # Controls the main application loop
        print("CalculatorUI initialized, ready to interact with user.")
    def start(self) -> None:
        print("Welcome to the Command Line Calculator!")
        while self.running:
            self.showMenu()
            choice: str = input("Enter your choice (1-6): ").strip()
            if choice == '6':
                self.running = False
                print("Exiting calculator. Goodbye!")
            elif choice in ['1', '2', '3', '4', '5']:
                self.performCalculation(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")
            print("-" * 30) # Separator for clear output
    def showMenu(self) -> None:
        current_result: float = self.calculator.getResult()
        print("\n--- Calculator Menu ---")
        print(f"Current Result: {current_result:.2f}")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Clear")
        print("6. Exit")
        print("-----------------------")
    def getNumberInput(self, prompt: str) -> float:
        while True:
            try:
                value_str: str = input(prompt).strip()
                value: float = float(value_str)
                return value
            except ValueError:
                print("Invalid input. Please enter a valid floating-point number.")
            except Exception as e:
                print(f"An unexpected error occurred during input: {e}. Please try again.")
    def performCalculation(self, choice: str) -> None:
        num1: float
        num2: float
        operator: str = ""
        result: float
        if choice == '5':
            self.calculator.clear()
            print("Operation: Calculator state cleared.")
            return
        num1 = self.getNumberInput("Enter the first number: ")
        num2 = self.getNumberInput("Enter the second number: ")
        try:
            if choice == '1':
                operator = "+"
                result = self.calculator.add(num1, num2)
            elif choice == '2':
                operator = "-"
                result = self.calculator.subtract(num1, num2)
            elif choice == '3':
                operator = "*"
                result = self.calculator.multiply(num1, num2)
            elif choice == '4':
                operator = "/"
                result = self.calculator.divide(num1, num2)
            print(f"\n{num1} {operator} {num2} = {result:.2f}")
        except ValueError as e:
            print(f"Calculation error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred during calculation: {e}")

if __name__ == "__main__":
    calculator = Calculator()
    try:
        calculator_ui = CalculatorUI(calculator)
    except TypeError:
        calculator_ui = CalculatorUI()
    if hasattr(calculator_ui, 'calculator') and getattr(calculator_ui, 'calculator', None) is None:
        setattr(calculator_ui, 'calculator', calculator)
    if hasattr(calculator_ui, 'start') and callable(getattr(calculator_ui, 'start')):
        calculator_ui.start()

