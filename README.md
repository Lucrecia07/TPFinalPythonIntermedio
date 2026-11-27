# Sistema de Gestión de Inventario

Aplicación de escritorio para gestionar productos, clientes y ventas aplicando arquitectura en capas (MVC en el backend y diseño modular en el frontend).

## Instalación y configuración del entorno

**IMPORTANTE:** Ejecutar todos los comandos parados en la carpeta raíz del proyecto.

### Paso 1: Clonar el repositorio
```bash
git clone <URL_del_repositorio>
```

### Paso 2: Crear el entorno virtual
* **Windows:**
  ```bash
  python -m venv .venv
  ```
* **macOS / Linux:**
  ```bash
  python3 -m venv .venv
  ```

### Paso 3: Activar el entorno virtual
* **Windows (PowerShell - por defecto en VS Code):**
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
* **Windows (CMD):**
  ```cmd
  .\.venv\Scripts\activate.bat
  ```
* **Git Bash (Windows):**
  ```bash
  source .venv/Scripts/activate
  ```
* **Linux / macOS:**
  ```bash
  source .venv/bin/activate
  ```
*(Al activarlo, aparecerá `(.venv)` a la izquierda de la consola).*

### Paso 4: Instalar las librerías
Con el entorno virtual activo, ejecutar:
```bash
pip install -r requirements.txt
```

## Ejecución del sistema

### Paso 5: Levantar la API (Backend)
En la primera terminal (con `(.venv)` activo):
```bash
python main.py
```

### Paso 6: Levantar el Frontend (Interfaz Gráfica)
Abrir una **segunda terminal**, activar `(.venv)` y ejecutar:
```bash
python run_gui.py
```