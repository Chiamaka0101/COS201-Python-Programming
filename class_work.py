

# 29-10-25 COS 201 Class
import flet as ft


class Servies:
    def _init_(self):
        pass

    def loadFile(self):
        pass

    def transcribe(self):
        pass


def main(page: ft.Page):
    page.title = "Codilax-STT"
    page.bgcolor = "black"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.window.width = 550
    page.window.height = 360
    page.window.center()

    txt_number1 = ft.TextField(value='0', text_align=ft.TextAlign.RIGHT, width=100)
    txt_number2 = ft.TextField(value='0', text_align=ft.TextAlign.RIGHT, width=100)
    operator = ft.TextField(value='+', text_align=ft.TextAlign.RIGHT, width=100)
    # Object creation
    services = Servies()


    def compute ():
        operand1 = int(txt_number1.value)
        operand2 = int(txt_number2.value)
        op = operator.value

        if (op == "+"):
            result = operand1 + operand2
        elif (op == "-"):
            result = operand1 - operand2
        elif (op == "*"):
            result = operand1 * operand2
        elif (op == "/"):
            result = operand1 / operand2

    page.add(

        ft.Column(
            [

                ft.Row(
                    controls=[
                        txt_number1,
                        operator,
                        txt_number2,
                    ]
                ),


                ft.Row(
                    controls=[
                        ft.FilledButton(
                                "Compute",
                                bgcolor="#263238",
                                icon=ft.Icons.CALCULATE,
                                on_click=compute
                            ),
                        ft.TextField(
                            read_only=True,
                        )
                    ]
                )

            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=30
        )
    )


ft.app(main)




