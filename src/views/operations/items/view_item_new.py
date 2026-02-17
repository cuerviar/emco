import flet as ft
from controllers.item.item_controller import add


def view_item_new(ir_item_list, page):

    nombre = ft.TextField(hint_text="nombre del item", expand=True)

    dialog = ft.AlertDialog(
        title=ft.Text("Exito"),
        content=ft.Text("Se agrego el item"),
        alignment=ft.Alignment.CENTER,
        title_padding=ft.Padding.all(25),
    )

    def item_agregar(e):
        add(nombre.value)
        nombre.value = ""
        page.show_dialog(dialog)

    return ft.Column(
        controls=[
            ft.Text("Aquí iría la información técnica del producto..."),
            ft.Button(
                "volver a items", icon=ft.icons.Icons.ARROW_BACK, on_click=ir_item_list
            ),
            nombre,
            ft.Button(content="Agregar", on_click=item_agregar),
        ]
    )
