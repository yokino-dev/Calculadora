import flet as ft

def main(page: ft.Page):
    page.title ="Calculadora"
    page.window_width = 300
    page.window_height = 400

    tela = ft.TextField(value="12", text_align="right", width=200)

    def clicar(e):
        tela.value += "1"
        page.update()


    page.add(tela)

ft.app(target=main)