import flet as ft

from views.home.view import inicio_view
from views.operations.view import operaciones_view
from views.balance.view import saldos_view
from views.inventory.view import inventario_view
from navigation import build_navigation

from views.operations.items.view_item_list import view_item_list
from views.operations.items.view_item_new import view_item_new


def main(page: ft.Page):
    page.title = "EMCO"

    def ir_item_list(e):
        content.controls.clear()
        content.controls.append(
            view_item_list(ir_operaciones=ir_operaciones, ir_item_new=ir_item_new)
        )
        page.update()

    # Función para regresar
    def ir_operaciones(e):
        content.controls.clear()
        content.controls.append(operaciones_view(ir_item_list=ir_item_list))
        page.update()

    # Crear vistas

    def ir_item_new(e):
        content.controls.clear()
        content.controls.append(view_item_new(ir_item_list=ir_item_list, page=page))
        page.update()

    views = [
        inicio_view(),
        operaciones_view(ir_item_list=ir_item_list),
        saldos_view(),
        inventario_view(),
    ]

    # Contenedor central
    content = ft.Column(expand=True)

    # Cambio de navegación
    def nav_change(e):
        index = e.control.selected_index
        content.controls.clear()
        content.controls.append(views[index])
        page.update()

    # Navegación
    page.navigation_bar = build_navigation(nav_change)

    # Vista inicial
    content.controls.append(views[0])
    page.add(content)


if __name__ == "__main__":
    ft.run(main)
