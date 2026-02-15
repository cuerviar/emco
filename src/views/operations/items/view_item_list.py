import flet as ft


def view_item_list(ir_operaciones, ir_item_new):
    return ft.Column(
        controls=[
            ft.Text("Lista de items"),
            ft.ElevatedButton("nuevo item", on_click=ir_item_new),
            ft.ElevatedButton("volver a operaciones", on_click=ir_operaciones),
        ]
    )
