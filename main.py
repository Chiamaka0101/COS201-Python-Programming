import flet as ft
import speech_recognition as sr
import os

uploaded_file_path = None  # Store path of uploaded file

def transcribe_audio(file_path):
    recognizer = sr.Recognizer()
    with sr.AudioFile(file_path) as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        return "Sorry, could not understand the audio."
    except sr.RequestError as e:
        return f"Could not request results; {e}"

def main(page: ft.Page):
    page.title = "VocalScribe by SparkleStack"
    # page.title.center()
    page.window.width = 500
    page.window.height = 500
    page.window.maximizable = False
    page.window.resizable = False
    uploaded_file_path = None
    page.window.center()

    audio_transcription = ft.TextField(
        label="Audio transcription",
        read_only=True,
        multiline=True,
        min_lines=10,
        max_lines=20,
        expand=True
    )

    def upload_file_result(e: ft.FilePickerResultEvent):
        nonlocal uploaded_file_path
        if e.files:
            uploaded_file_path = e.files[0].path
            page.snack_bar = ft.SnackBar(ft.Text(f"File uploaded: {uploaded_file_path}"))
            page.snack_bar.open = True
            page.update()

    file_picker = ft.FilePicker(on_result=upload_file_result)
    page.overlay.append(file_picker)

    def transcribe_clicked(e):
        if not uploaded_file_path:
            audio_transcription.value = "Please upload a WAV file first."
        else:
            audio_transcription.value = "Transcribing..."
            page.update()
            result = transcribe_audio(uploaded_file_path)
            audio_transcription.value = result
        page.update()

    def download_clicked(e):
        if audio_transcription.value.strip():
            with open("transcription.txt", "w") as f:
                f.write(audio_transcription.value)
            page.snack_bar = ft.SnackBar(ft.Text("Transcription saved as 'transcription.txt'"))
            page.snack_bar.open = True
            page.update()

    upload_btn = ft.FilledButton("Choose/Upload Audio File",
                                   icon=ft.Icons.UPLOAD_FILE,
                                   bgcolor="darkgrey",
                                   color="White",
                                   on_click=lambda e: file_picker.pick_files(allow_multiple=False))
    # record_btn = ft.ElevatedButton("Record Audio (Not implemented)")
    transcribe_btn = ft.FilledButton("Transcribe", on_click=transcribe_clicked, bgcolor="darkgrey", color="White",)
    download_btn = ft.FilledButton("Download as .txt", on_click=download_clicked, bgcolor="darkgrey", color="White",)

    page.add(
        ft.Text("🎙 VocalScribe", size=30, weight=ft.FontWeight.BOLD,color=ft.Colors.PINK
),


        ft.Row([upload_btn], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),


        audio_transcription,


        ft.Row([transcribe_btn, download_btn], alignment=ft.MainAxisAlignment.SPACE_BETWEEN)
    )


ft.app(target=main)

