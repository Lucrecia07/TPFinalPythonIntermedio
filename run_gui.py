# Este archivo enciende la aplicación.

# Importación para encapsular la ventana e inicializar los componentes del sistema.
from frontend.app import MainWindow

if __name__ == "__main__": # Validación de entrada para asegurar que el script solo se ejecuta cuando es llamado de forma directa.
    app = MainWindow() # Intancia el objeto de la ventana principal, activando la configuración inicial.
    app.mainloop() # refresca continuamente la pantalla.