import flet as ft

def build_navigation(on_change):
    return ft.NavigationBar(
        destinations=[
            ft.NavigationBarDestination(icon=ft.Icons.HOME, label="INICIO"),
            ft.NavigationBarDestination(icon=ft.Icons.CHANGE_CIRCLE, label="OPERACIONES"),
            ft.NavigationBarDestination(icon=ft.Icons.BOOK, label="SALDOS"),
            ft.NavigationBarDestination(icon=ft.Icons.INVENTORY, label="INVENTARIO"),
        ],
        on_change=on_change
    )
