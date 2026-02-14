import flet as ft

from views.home.view import inicio_view
from views.operations.view import operaciones_view
from views.balance.view import saldos_view
from views.inventory.view import inventario_view
from navigation import build_navigation


def main(page: ft.Page):
    page.title = "EMCO"

    # Crear vistas
    views = [
        inicio_view(),
        operaciones_view(),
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
