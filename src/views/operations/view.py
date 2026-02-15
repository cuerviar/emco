import flet as ft
from sheets_actions import agregar_nueva_fila, editar, leer_sheet

def operaciones_view():
    return ft.Column(controls=[
        ft.Text("🔄 OPERACIONES"),
        ft.Button(content="Enabled button", on_click=leer_filas),
        ft.Button(content="Agregar", on_click=agregar_fila),
        ft.Button(content="Editar", on_click=editar_celda),
        ])

def leer_filas():
    print("leer datos")
    print(leer_sheet())

def agregar_fila():
    print("agregando fila")
    print(agregar_nueva_fila())

def editar_celda():
    print("editando celda")
    print(editar())