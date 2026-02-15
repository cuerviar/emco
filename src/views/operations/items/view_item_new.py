import flet as ft

def view_item_new(ir_item_list):

    nombre = ft.TextField(hint_text="nombre del item", expand=True)

    def item_agregar():
        nombre.value = ""
    
    return ft.Column(
        controls=[
            ft.Text("Aquí iría la información técnica del producto..."),
            ft.ElevatedButton(
                "volver a items", icon=ft.icons.Icons.ARROW_BACK, on_click=ir_item_list
            ),
            nombre,
            ft.Button(content="Agregar", on_click=item_agregar)
        ]
    )
