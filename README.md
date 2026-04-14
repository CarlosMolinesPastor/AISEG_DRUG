# AISEG DRUGS

Aplicación móvil desarrollada con Flet (Python) para consultar infracciones de drogas según la legislación española.

## Descripción

AISEG DRUGS permite a los usuarios consultar si una cantidad determinada de una sustancia psicoactiva constituye una infracción penal o administrativa según los límites establecidos por el Tribunal Supremo español.

### Características

- **Selección de sustancia**: Lista de las principales sustancias tóxicas (cocaína, heroína, marihuana, LSD, etc.)
- **Cálculo de infracción**: Compara la cantidad introducida con los límites legales
- **Modo claro/oscuro**: Soporte para ambos temas visuales
- **Información adicional**: 
  - Términos y condiciones
  - Fuente de datos oficial (Poder Judicial)
  - Página del proyecto

## Requisitos

- Python 3.9 o superior
- Flet 0.80.0

## Instalación

### 1. Clonar el repositorio

```bash
git clone <URL_DEL_REPOSITORIO>
cd aiseg_drugs
```

### 2. Crear entorno virtual (opcional pero recomendado)

```bash
# Con uv
uv venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows

# O con venv nativo
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\activate     # Windows
```

### 3. Instalar dependencias

```bash
# Con uv
uv pip install flet

# O con pip
pip install flet
```

## Ejecución

### Ejecutar como aplicación de escritorio

```bash
# Con uv
uv run flet run src

# Con el entorno activado
flet run src
```

### Ejecutar como aplicación web

```bash
uv run flet run src --web
```

## Construcción

### Android (APK)

```bash
cd src
flet build apk --project AisegDrugs --product "Aiseg Drugs"
```

El APK se generará en `src/build/apk/AisegDrugs.apk`

### Otros plataformas

```bash
# Linux
flet build linux

# macOS
flet build macos

# Windows
flet build windows

# iOS (solo en macOS)
flet build ipa
```

## Estructura del proyecto

```
aiseg_drugs/
├── .gitignore          # Archivos ignorados por git
├── README.md           # Este archivo
├── pyproject.toml      # Configuración del proyecto
├── uv.lock            # Lock de dependencias (uv)
├── src/
│   ├── main.py        # Código principal de la aplicación
│   ├── assets/
│   │   ├── drogas.png        # Imagen de cabecera
│   │   └── splash_android.png # Logo de la app
│   └── build/         # Directorio de builds (generado)
└── storage/           # Almacenamiento local (ignorado)
```

## Notas técnicas

- La aplicación usa Flet 0.80.0 por compatibilidad con la función `page.launch_url()`
- Los límites legales están basados en los cuadros del Tribunal Supremo español
- La aplicación requiere conexión a internet para abrir los enlaces externos

## Autor

Carlos Molines (aka karlinux)
Proyecto final de curso de DAM - 2026

## Licencia

Copyright 2026 - Todos los derechos reservados
