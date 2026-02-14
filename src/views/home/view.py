import flet as ft

def inicio_view():
    return ft.Column(
        expand=True,
        alignment=ft.MainAxisAlignment.CENTER,
        #horizontal_alignment = ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Row(
                alignment=ft.MainAxisAlignment.CENTER,  # centra horizontal
                controls=[
                    ft.GridView(
                        width=180,
                        runs_count=2,
                        spacing=8,
                        controls=[
                            ft.Container(width=50, height=50, bgcolor=ft.Colors.PRIMARY, border_radius=8),
                            ft.Container(width=50, height=50, bgcolor=ft.Colors.SECONDARY, border_radius=8),
                            ft.Container(width=50, height=50, bgcolor=ft.Colors.TERTIARY, border_radius=8),
                            ft.Container(width=50, height=50, bgcolor=ft.Colors.ERROR, border_radius=8),
                        ],
                    )
                ]
            )
        ]
    )