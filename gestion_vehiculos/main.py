import flet as ft
from tipos_vehiculos import Auto, Moto

def main(page: ft.Page):
    page.title = "Sistema de Gestión DevOps"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 40

    # Componentes de la interfaz
    txt_modelo = ft.TextField(label="Nombre del Modelo", width=300)
    txt_precio = ft.TextField(label="Precio Base ($)", value="1000", width=300)
    
    # Selector de tipo de vehículo
    dd_tipo = ft.Dropdown(
        label="Tipo de Vehículo",
        width=300,
        options=[
            ft.dropdown.Option("Auto"),
            ft.dropdown.Option("Moto"),
        ],
        value="Auto" # Valor por defecto
    )
    
    lbl_resultado = ft.Text(size=18,color="blue", weight="bold")

    def procesar_seleccion(e):
        try:
            precio = float(txt_precio.value)
            modelo = txt_modelo.value if txt_modelo.value else "Genérico"
            
            # Lógica polimórfica: instanciamos según la selección[cite: 3]
            if dd_tipo.value == "Auto":
                vehiculo = Auto(modelo, precio)
            else:
                vehiculo = Moto(modelo, precio)
            
            # Ejecutamos el método común[cite: 3]
            resultado = vehiculo.calcular_costo()
            lbl_resultado.value = f"Resultado: {dd_tipo.value} {vehiculo.modelo} -> Costo Final: ${resultado}"
            page.update()
            
        except ValueError:
            lbl_resultado.value = "Error: Ingrese un precio numérico válido."
            page.update()

    btn_calcular = ft.FilledButton(
        "Calcular Presupuesto", 
        on_click=procesar_seleccion
    )

    # Organización visual
    page.add(
        ft.Column(
            [
                ft.Text("Cotizador de Vehículos", size=25, weight="bold"),
                txt_modelo,
                txt_precio,
                dd_tipo,
                btn_calcular,
                lbl_resultado,
            ],
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20
        )
    )

if __name__ == "__main__":
    ft.app(target=main, view=ft.AppView.WEB_BROWSER, port=8088, host="0.0.0.0")