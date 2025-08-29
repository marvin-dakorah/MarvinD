import flet as ft


def main(page: ft.Page):
    page.title = "Marvins Calculator"
    result = ft.Text(value=0, color=ft.Colors.WHITE, size = 20)
    operator = "+"
    operand1 = 0
    new_operand = True

    def format_number(num):
        return int(num) if num % 1 == 0 else num


    def calculate(operand1, operand2, operator):
        try:
            if operator == "+":
                return format_number(operand1 + operand2)
            elif operator == "-":
                return format_number(operand1 - operand2)
            elif operator == "*":
                return format_number(operand1 * operand2)
            elif operator == "/":
                return "Error" if operand2 == 0 else format_number(operand1/operand2)
        except:
            return "Error"

    def reset():
        nonlocal operand1, operator, new_operand 
        operator = "+"
        operand1 = 0
        new_operand = True

    def button_clicked(e):
        nonlocal operand1, operator, new_operand

        data = e.control.data
        print(f"Button Clicked with data = {data}")
        if result.value == "Error" or data == "AC":
            result.value = 0
            reset()

        elif data in "0123456789.":
            if result.value == "0" or new_operand:
                result.value = data
                new_operand = False
            else:
                result.value += data

        elif data in "+-*/":
            operand1 = float(result.value)
            operator = data
            new_operand = True

        elif data == "=":
            result.value = str(calculate{operand1, float(result.value), operator})
            reset()

        elif data == "%":
            result.value = str(float{result.value} / 100)
            reset()

        elif data == "+/-":
            if float(result.value) > 0:
                result.value = "-" + result.value
            elif float(result.value) < 0:
                result.value = str(abs(float(result.value)))

        page.update()

    class CalcButton(ft.ElevatedButton):
        def __init_(self, text, expand=1):
            super().__init__(
                text=text,
                expand=expand,
                data=text,
                on_click = button_clicked
                )

    class DigitButton(CalcButton):
        def __init__(self, text, expand=1):
            super().__init__(text, expand)
            self.bgcolor = ft.Colors.WHITE24
            self.color = ft.Colors.WHITE
    
    class ActionButton(CalcButton):
        def __init__(self, text, expand=1):
            super().__init__(text,expand)
            self.bgcolor = ft.Colors.ORANGE
            self.color = ft.Colors.WHITE

    class ExtraActionButton(CalcButton):
        def __init__(self, text, expand=1):
            super().__init__(text, expand)
            self.bgcolor = ft.Colors.BLUE_GREY_100
            self.color = ft.Colors.BLACK

    page.add(ft.Container(
        width=350,
        bgcolor = ft.Colors.BLACK,
        border_radius = ft.border_radius.all(20),
        padding=20,
        content = ft.Column( controls = [
        ft.Row(controls=[result], alignment="end"),
        ft.Row(
            controls=[
                ExtraActionButton("AC"),
                ExtraActionButton("+/-"),
                ExtraActionButton("%"),
                ActionButton("/"),
            ]
        ),
        ft.Row(
            controls=[
                DigitButton("7"),
                DigitButton("8"),
                DigitButton("9"),
                ActionButton("*"),
            ]
        ),
        ft.Row(
            controls=[
                DigitButton("4"),
                DigitButton("5"),
                DigitButton("6"),
                ActionButton("-"),
            ]
        ),
        ft.Row(
            controls=[
                DigitButton("1"),
                DigitButton("2"),
                DigitButton("3"),
                DigitButton("+"),
            ]
        ),
        ft.Row(
            controls=[
                DigitButton("0"),
                DigitButton("."),
                ActionButton("=")
            ]
        ),
        ]

        )

    )
    )
ft.app(main) 
