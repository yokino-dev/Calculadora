import flet as ft

def main(page: ft.Page):
    page.title ="Calculadora"
    page.window_width = 200
    page.window_height = 300

    tela = ft.TextField(value="12", text_align="right", width=200)

    


    def clicar(e):
        numero = e.control.data
        tela.value += numero
        page.update()

    botao1 = ft.ElevatedButton(text="1", on_click=clicar)
    botao2 = ft.ElevatedButton(text="2", on_click=clicar)
    botao3 = ft.ElevatedButton(text="3", on_click=clicar)

    page.add(tela, botao1,botao2,botao3 )

ft.app(target=main)