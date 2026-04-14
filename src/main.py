"""
AISEG DRUGS - Aplicación para consultar infracciones de drogas

Esta aplicación permite consultar si una cantidad de droga possessionada
supone una infracción penal o administrativa según la ley española.
"""

import flet as ft


# =============================================================================
# CONFIGURACIÓN DEL TEMA DE LA APLICACIÓN
# =============================================================================

def configurar_tema(page):
    """
    Configura el tema visual de la aplicación.
    - Define modo claro/oscuro
    - Configura colores base (azul)
    - Establece propiedades de adaptación móvil
    """
    page.adaptive = True           # Habilita diseño adaptativo para móvil
    page.padding = 0              # Elimina márgenes externos
    page.spacing = 0              # Elimina espaciado entre controles
    page.theme_mode = ft.ThemeMode.LIGHT  # Inicia en modo claro
    # Define esquema de colores azul para ambos temas
    page.theme = ft.Theme(color_scheme_seed=ft.Colors.BLUE_800)
    page.dark_theme = ft.Theme(color_scheme_seed=ft.Colors.BLUE_800)
    page.bgcolor = ft.Colors.BLUE_100  # Color de fondo inicial


# =============================================================================
# CAMBIO DE MODO CLARO/OSCURO
# =============================================================================

def cambiar_modo(page, icon_darklight, contenedor_p, dropdown, texto_cantidad):
    """
    Cambia entre modo claro y oscuro.
    Actualiza el icono, colores de fondo y bordes de los campos.
    
    Args:
        page: Página de Flet
        icon_darklight: Botón de icono para cambiar modo
        contenedor_p: Contenedor principal de la app
        dropdown: Menú desplegable de sustancias
        texto_cantidad: Campo de texto para cantidad
    """
    # Invierte el modo actual
    page.theme_mode = (
        ft.ThemeMode.DARK
        if page.theme_mode == ft.ThemeMode.LIGHT
        else ft.ThemeMode.LIGHT
    )
    
    # Cambia icono según el modo
    icon_darklight.icon = (
        ft.icons.Icons.LIGHT_MODE if page.theme_mode == ft.ThemeMode.DARK 
        else ft.icons.Icons.DARK_MODE
    )
    
    # Actualiza colores de fondo según el modo
    page.bgcolor = (
        ft.Colors.BLUE_800
        if page.theme_mode == ft.ThemeMode.DARK
        else ft.Colors.BLUE_100
    )
    page.appbar.bgcolor = (
        ft.Colors.BLUE_900
        if page.theme_mode == ft.ThemeMode.DARK
        else ft.Colors.BLUE_200
    )
    contenedor_p.bgcolor = (
        ft.Colors.BLUE_800
        if page.theme_mode == ft.ThemeMode.DARK
        else ft.Colors.BLUE_100
    )
    
    # Actualiza colores de bordes para visibilidad
    dropdown.border_color = (
        ft.Colors.WHITE if page.theme_mode == ft.ThemeMode.DARK 
        else ft.Colors.BLACK
    )
    texto_cantidad.border_color = (
        ft.Colors.WHITE if page.theme_mode == ft.ThemeMode.DARK 
        else ft.Colors.BLACK
    )
    
    # Fuerza actualización de los controles
    dropdown.update()
    texto_cantidad.update()
    icon_darklight.update()
    page.update()


# =============================================================================
# APPBAR (BARRA SUPERIOR)
# =============================================================================

def crear_appbar(icon_darklight, page, on_menu_click):
    """
    Crea la barra superior de la aplicación.
    
    Args:
        icon_darklight: Icono para cambiar modo claro/oscuro
        page: Página de Flet
        on_menu_click: Función callback para el botón de menú
    
    Returns:
        ft.AppBar: La barra de aplicación configurada
    """
    return ft.AppBar(
        leading=ft.Image(
            src="assets/splash_android.png",  # Logo en la esquina
            width=30,
            height=30,
            fit=ft.BoxFit.CONTAIN,
        ),
        title=ft.Text("AISEG DRUG", weight=ft.FontWeight.BOLD),
        center_title=False,
        bgcolor=ft.Colors.BLUE_200,
        actions=[
            icon_darklight,                    # Botón modo claro/oscuro
            ft.IconButton(
                icon=ft.icons.Icons.MENU,
                on_click=on_menu_click,       # Botón para abrir menú
            ),
        ],
    )


# =============================================================================
# MENÚ DE LA APLICACIÓN
# =============================================================================

def crear_menu_dialogo(page, url_launcher):
    """
    Crea el diálogo del menú con opciones:
    - Términos y condiciones
    - Fuente de Datos (abre URL externa)
    - Página del proyecto (abre URL externa)
    
    Args:
        page: Página de Flet
        url_launcher: (Parámetro no utilizado,保留 por compatibilidad)
    
    Returns:
        ft.AlertDialog: Diálogo con las opciones del menú
    """
    def cerrar(e):
        """Cierra el diálogo del menú"""
        page.pop_dialog()

    def abrir_fuente_click(e):
        """
        Abre la página del Poder Judicial (fuente de datos oficial)
        en el navegador externo.
        """
        page.pop_dialog()
        # Usa run_task con función async para abrir URL externa
        async def launch():
            await page.launch_url("https://www.poderjudicial.es/cgpj/es/Poder-Judicial/Tribunal-Supremo/Actividad-del-TS/Estudios/Cuadros-de-cantidades-de-notoria-importancia-y-dosis-minimas-psicoactivas-de-las-principales-sustancias-toxicas-objeto-de-trafico-de-drogas--actualmente-vigente")
        page.run_task(launch)

    def abrir_proyecto_click(e):
        """
        Abre la página del proyecto en el navegador externo.
        """
        page.pop_dialog()
        async def launch():
            await page.launch_url("https://aiseg.karlinux.com")
        page.run_task(launch)

    def abrir_terminos_click(e):
        """Abre el diálogo de términos y condiciones"""
        terminos = crear_dialogo_terminos(page)
        page.show_dialog(terminos)

    # Crea el diálogo con las opciones
    menu_dialog = ft.AlertDialog(
        modal=False,  # No bloquea otras interacciones
        title=ft.Text("Menú"),
        content=ft.Column(
            controls=[
                ft.TextButton("Términos y condiciones", on_click=abrir_terminos_click),
                ft.TextButton("Fuente de Datos", on_click=abrir_fuente_click),
                ft.TextButton("Página del proyecto", on_click=abrir_proyecto_click),
            ],
            tight=True,
        ),
        actions=[
            ft.TextButton("Cerrar", on_click=cerrar),
        ],
    )
    return menu_dialog


# =============================================================================
# TÉRMINOS Y CONDICIONES
# =============================================================================

def crear_dialogo_terminos(page):
    """
    Crea el diálogo de términos y condiciones.
    Muestra información sobre el autor y copyright.
    
    Args:
        page: Página de Flet
    
    Returns:
        ft.AlertDialog: Diálogo con los términos
    """
    def cerrar_dialogo(e):
        """Cierra el diálogo de términos"""
        page.pop_dialog()

    terminos_y_condiciones = ft.AlertDialog(
        modal=True,  # Bloquea otras interacciones
        title=ft.Text("Términos y condiciones"),
        content=ft.Text(
            "AISEG es un software realizado por Carlos Molines (aka karlinux) "
            "para el proyecto final de curso de DAM. Copyright 2026",
            text_align=ft.TextAlign.JUSTIFY,
        ),
        actions=[
            ft.TextButton("Aceptar", on_click=cerrar_dialogo),
        ],
        actions_alignment=ft.MainAxisAlignment.END,
    )
    return terminos_y_condiciones


def abrir_terminos(page):
    """
    Muestra el diálogo de términos y condiciones.
    
    Args:
        page: Página de Flet
    """
    dialogo = crear_dialogo_terminos(page)
    page.show_dialog(dialogo)


# =============================================================================
# DIÁLOGO DE INFRACCIÓN PENAL
# =============================================================================

def crear_dialogo_penal(page, mensaje):
    """
    Crea el diálogo de advertencia cuando hay infracción penal.
    
    Args:
        page: Página de Flet
        mensaje: Texto con los detalles de la infracción
    
    Returns:
        ft.AlertDialog: Diálogo de advertencia penal
    """
    def cerrar_dlg_penal(e):
        """Cierra el diálogo"""
        page.pop_dialog()

    resultado_dlg_penal = ft.AlertDialog(
        modal=True,
        # Título con emojis de advertencia y color rojo
        title=ft.Container(
            content=ft.Text(
                "⚠️ INFRACCIÓN PENAL ⚠️", 
                color=ft.Colors.RED, 
                weight=ft.FontWeight.BOLD, 
                size=18
            ),
            alignment=ft.alignment.Alignment(0, 0),  # Centrado
        ),
        content=ft.Text(mensaje, text_align=ft.TextAlign.CENTER),
        actions=[
            ft.TextButton("Aceptar", on_click=cerrar_dlg_penal),
        ],
        actions_alignment=ft.MainAxisAlignment.CENTER,
    )
    return resultado_dlg_penal


def abrir_dlg_penal(page, mensaje):
    """
    Muestra el diálogo de infracción penal.
    
    Args:
        page: Página de Flet
        mensaje: Texto con los detalles de la infracción
    """
    dlg_penal = crear_dialogo_penal(page, mensaje)
    page.show_dialog(dlg_penal)


# =============================================================================
# LÓGICA DE INFRACCIONES
# =============================================================================

def tipo_infraccion(droga, cantidad):
    """
    Determina el tipo de infracción según la sustancia y cantidad.
    
    Compara la cantidad possessionada con los límites legales establecidos
    por el Tribunal Supremo español.
    
    Args:
        droga: Nombre de la sustancia (string)
        cantidad: Cantidad en gramos (float)
    
    Returns:
        str: Mensaje indicando si es infracción penal o administrativa
    """
    # Texto inicial del resultado
    texto = f"La cantidad de {cantidad} g de {droga} supone una infracción "
    
    # Mensajes según tipo de infracción
    penal = '"PENAL".\nLa cantidad máxima permitida en vía pública es de '
    admin = "administrativa.\n La cantidad máxima permitida en vía pública es de "
    
    # Límites legales (en gramos) según el Tribunal Supremo español
    limites = {
        "cocaina": 7.5,
        "heroina": 3,
        "metamfetamina": 2.4,
        "marihuana": 100,
        "lsd": 0.003,
        "metadona": 1.2,
        "cristal": 2.4,
        "hachis": 25,
        "speed": 0.9,
        "morfina": 10,
        "ketamina": 1,
        "fentanilo": 0.5,
        "hoja de coca": 2000,
        "extasis liquido": 105,
        "dimetriltriptamina": 50,
    }
    
    # Unidades especiales para ciertas sustancias
    unidades = {
        "hoja de coca": "2 kg",
        "extasis liquido": "105 ml",
        "lsd": "0.003 g",
    }
    
    # Busca el límite para la sustancia
    droga_key = droga.lower()
    if droga_key in limites:
        limite = limites[droga_key]
        # Obtiene la unidad correcta o usa gramos por defecto
        unidad = unidades.get(droga_key, f"{limite} g")
        
        # Determina tipo de infracción
        if cantidad > limite:
            texto += penal + unidad
        else:
            texto += admin + unidad
    else:
        texto = "Sustancia no reconocida."
    
    return texto


# =============================================================================
# VALIDACIÓN DE CAMPOS
# =============================================================================

def validar_campos(dropdown, texto_cantidad):
    """
    Valida que se hayan completado todos los campos del formulario.
    
    Args:
        dropdown: Menú desplegable con la sustancia
        texto_cantidad: Campo de texto con la cantidad
    
    Returns:
        bool: True si todos los campos están llenos, False en caso contrario
    """
    if (
        dropdown.value is None
        or texto_cantidad.value is None
        or texto_cantidad.value == ""
    ):
        return False
    return True


# =============================================================================
# MENSAJES DE AVISO (DIÁLOGOS)
# =============================================================================

def mostrar_snackbar(page, mensaje):
    """
    Muestra un mensaje de aviso al usuario.
    Se usa para errores de validación.
    
    Args:
        page: Página de Flet
        mensaje: Texto del aviso
    """
    def cerrar(e):
        page.pop_dialog()

    dialogo = ft.AlertDialog(
        modal=False,
        title=ft.Text("Aviso"),
        content=ft.Text(mensaje, text_align=ft.TextAlign.CENTER),
        actions=[
            ft.TextButton("Aceptar", on_click=cerrar),
        ],
        actions_alignment=ft.MainAxisAlignment.CENTER,
    )
    page.show_dialog(dialogo)


# =============================================================================
# MANEJO DE RESPUESTAS
# =============================================================================

def manejar_respuesta(page, dropdown, texto_cantidad, label_resultado):
    """
    Maneja la respuesta cuando el usuario pulsa "Comprobar Datos".
    Valida campos, calcula infracción y muestra resultados.
    
    Args:
        page: Página de Flet
        dropdown: Menú desplegable con sustancias
        texto_cantidad: Campo de texto con cantidad
        label_resultado: Etiqueta para mostrar el resultado
    """
    # Valida que se hayan completado los campos
    if not validar_campos(dropdown, texto_cantidad):
        mostrar_snackbar(page, "Por favor, complete todos los campos.")
        return
    
    # Valida que la cantidad sea un número válido
    try:
        cantidad = float(texto_cantidad.value)
    except ValueError:
        mostrar_snackbar(page, "Por favor, introduzca una cantidad válida.")
        return
    
    # Obtiene la sustancia seleccionada
    droga = dropdown.value
    
    # Calcula el tipo de infracción
    resultado = tipo_infraccion(droga, cantidad)
    print(resultado)  # Para depuración
    
    # Muestra el resultado en la etiqueta
    label_resultado.value = resultado
    label_resultado.update()
    
    # Si es infracción penal, muestra diálogo de advertencia
    if "PENAL" in resultado:
        abrir_dlg_penal(page, resultado)
    
    page.update()


# =============================================================================
# CREACIÓN DE CONTROLES DE LA INTERFAZ
# =============================================================================

def crear_dropdown():
    """
    Crea el menú desplegable para seleccionar la sustancia.
    
    Returns:
        ft.Dropdown: Menú desplegable con las opciones de drogas
    """
    return ft.Dropdown(
        options=[
            ft.dropdown.Option("Cocaina"),
            ft.dropdown.Option("Heroina"),
            ft.dropdown.Option("Metamfetamina"),
            ft.dropdown.Option("Marihuana"),
            ft.dropdown.Option("LSD"),
            ft.dropdown.Option("Metadona"),
            ft.dropdown.Option("Cristal"),
            ft.dropdown.Option("Hachis"),
            ft.dropdown.Option("Speed"),
            ft.dropdown.Option("Morfina"),
            ft.dropdown.Option("Ketamina"),
            ft.dropdown.Option("Fentanilo"),
            ft.dropdown.Option("Hoja de Coca"),
            ft.dropdown.Option("Extasis Liquido"),
            ft.dropdown.Option("Dimetriltriptamina"),
        ],
        label="Selecciona una sustancia",
        width=300,
    )


def crear_textfield():
    """
    Crea el campo de texto para introducir la cantidad en gramos.
    
    Returns:
        ft.TextField: Campo de texto numérico
    """
    return ft.TextField(
        label="Cantidad en gramos",
        keyboard_type=ft.KeyboardType.NUMBER,
        width=300,
    )


def crear_boton(on_click):
    """
    Crea el botón de comprobación de datos.
    
    Args:
        on_click: Función callback al pulsar el botón
    
    Returns:
        ft.ElevatedButton: Botón elevado con texto
    """
    return ft.ElevatedButton(
        content=ft.Text("COMPROBAR DATOS", weight=ft.FontWeight.BOLD),
        on_click=on_click,
        width=300,
    )


def crear_label_resultado():
    """
    Crea la etiqueta donde se mostrará el resultado de la consulta.
    
    Returns:
        ft.Text: Etiqueta de texto vacía inicialmente
    """
    return ft.Text(
        value="",
        size=16,
        text_align=ft.TextAlign.CENTER,
        weight=ft.FontWeight.BOLD,
    )


def crear_contenedor_principal(dropdown, texto_cantidad, boton_comprobacion, label_resultado):
    """
    Crea el contenedor principal con todos los elementos de la interfaz.
    Incluye: logo, título, dropdown, campo de cantidad, botón y resultado.
    
    Args:
        dropdown: Menú desplegable de sustancias
        texto_cantidad: Campo de texto para cantidad
        boton_comprobacion: Botón de comprobación
        label_resultado: Etiqueta para mostrar resultado
    
    Returns:
        ft.Container: Contenedor con todos los elementos
    """
    return ft.Container(
        ft.Column(
            [
                # Logo de la aplicación
                ft.Container(
                    ft.Image(
                        src="assets/drogas.png",
                        width=320,
                        fit=ft.BoxFit.CONTAIN,
                    ),
                    padding=ft.Padding(32, 8, 32, 8),
                    alignment=ft.alignment.Alignment(0, 0),
                ),
                # Título de la aplicación
                ft.Container(
                    ft.Text(
                        "INFRACCIONES DE DROGAS",
                        text_align=ft.TextAlign.CENTER,
                        weight=ft.FontWeight.BOLD,
                        size=20,
                    ),
                    alignment=ft.alignment.Alignment(0, 0),
                    padding=ft.Padding(32, 8, 32, 8),
                ),
                # Menú desplegable de sustancias
                ft.Container(
                    dropdown,
                    alignment=ft.alignment.Alignment(0, 0),
                    padding=ft.Padding(32, 8, 32, 8),
                ),
                # Campo de cantidad
                ft.Container(
                    texto_cantidad,
                    alignment=ft.alignment.Alignment(0, 0),
                    padding=ft.Padding(32, 8, 32, 8),
                ),
                # Botón de comprobación
                ft.Container(
                    boton_comprobacion,
                    alignment=ft.alignment.Alignment(0, 0),
                    padding=ft.Padding(32, 8, 32, 8),
                ),
                # Etiqueta de resultado
                ft.Container(
                    label_resultado,
                    alignment=ft.alignment.Alignment(0, 0),
                    padding=ft.Padding(32, 8, 32, 8),
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=10,
            height=720,
            expand=True,
        ),
        alignment=ft.alignment.Alignment(0, -1),  # Centrado vertical
        padding=ft.Padding(0, 0, 0, 0),
        margin=ft.Margin(0, 0, 0, 0),
        bgcolor=ft.Colors.BLUE_100,
    )


# =============================================================================
# FUNCIÓN PRINCIPAL
# =============================================================================

def main(page: ft.Page):
    """
    Función principal que inicializa la aplicación.
    Configura el tema, crea los controles y los añade a la página.
    
    Args:
        page: Página de Flet donde se renderiza la app
    """
    # Configura el tema visual
    configurar_tema(page)

    # Crea los controles de entrada
    dropdown = crear_dropdown()
    texto_cantidad = crear_textfield()
    label_resultado = crear_label_resultado()

    # Crea el botón para cambiar modo claro/oscuro
    icon_darklight = ft.IconButton(
        icon=ft.icons.Icons.DARK_MODE,
        on_click=lambda e: cambiar_modo(
            page, icon_darklight, contenedor_p, dropdown, texto_cantidad
        ),
        selected_icon=ft.icons.Icons.LIGHT_MODE,
    )

    # Crea el botón de comprobación
    boton_comprobacion = crear_boton(
        lambda e: manejar_respuesta(
            page, dropdown, texto_cantidad, label_resultado
        )
    )

    # Crea y añade el menú a la página
    menu_dialog = crear_menu_dialogo(page, None)
    page.overlay.append(menu_dialog)

    # Función para abrir el menú
    def on_menu_click(e):
        page.show_dialog(menu_dialog)

    # Crea el contenedor principal
    contenedor_p = crear_contenedor_principal(
        dropdown, texto_cantidad, boton_comprobacion, label_resultado
    )

    # Añade la barra superior
    page.appbar = crear_appbar(icon_darklight, page, on_menu_click)

    # Añade el contenedor principal a la página
    page.add(contenedor_p)


# Inicia la aplicación Flet
ft.app(target=main)
