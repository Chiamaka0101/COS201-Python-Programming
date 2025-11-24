# 27-10-25 COS201 Class


import flet as ft

def main(page: ft.Page):

    page.title = "Flet Practice"
    page.bgcolor= "black"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.window.width = 550
    page.window.height = 360
    page.window.center()

    txt_number = ft.TextField(value='0', text_align=ft.TextAlign.RIGHT, width=100)

    def minus_click(e):
        txt_number.value = str(int(txt_number.value) - 1)
        page.update()


    page.add(

        ft.Column(
            [

              ft.Row(
                  controls=[
                      ft.TextField(
                          label= "Choose .wav file",
                          expand= True,
                          filled=True,
                          # border=ft.InputBorder,
                          # bgcolor="White",
                          # border_color="Black",
                          color="grey"
                      ),


                      ft.FilledButton(
                          "Load .wav file",
                          # icon=ft.Icons.UPLOAD_FILE,
                          bgcolor="#263238",
                          color="white",
                          icon=ft.Icons.MIC,

                      ),
                    ]
                ),

                ft.Row(
                    alignment=ft.MainAxisAlignment.END,
                    controls=[
                        ft.Text(
                            "TRANSCRIPTION:",
                            expand=True,
                            color="white"
                        ),
                        ft.FilledButton(
                            "Transcribe",
                            bgcolor="#263238",
                            icon=ft.Icons.TEXT_SNIPPET,
                            # expand=True,
                            color="white"
                        ),
                    ]
                ),

                ft.TextField(
                    label="Audio Transcription",
                    multiline=True,
                    min_lines=4,
                    border_color="#03a9f4",
                    color="white",
                    read_only=True,
                    # expand = True,
                    filled=True
                )

            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=30

        )
    )

ft.app(main)