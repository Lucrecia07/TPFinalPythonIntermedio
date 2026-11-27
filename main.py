# Para levantarlo, tenemos que crear el archivo inicial, el punto de acceso.
from fastapi import FastAPI
from contextlib import asynccontextmanager

# Para crear la DB si no existe.
from app.database import init_db
# Importación de rutas para poder utilizar.
from app.routes.product_routes import router as product_router
from app.routes.customer_routes import router as customer_router
from app.routes.sale_routes import router as sale_router

# Permite crear un administrador de contexto asincrónico, para gestionar eventos dentro de la aplicación.
# Eventos a gestionar: la creación de la DB al momento de levantar al API.
# Función encargada del ciclo de vida del servidor.
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Cuando levantemos la API, va a ejecutar de manera asincrónica, va a esperar que se crea la DB
    si la DB no existe.
    Si la DB existe, no hace nada. 
    """
    init_db() # Se ejecuta una sola vez al encender la aplicación.
    yield # La ejecución que en pausa hasta que se finalice todo el proceso.

# Intanciar el APP.
app = FastAPI(
    # API de modelo de inventario.
    title="Inventory API (MVC)",
    version="1.0.0",
    lifespan=lifespan

)

# Listas rutas, para que cuando inicie, tenga todo el mapeo de todas las rutas que utlizamos.
app.include_router(product_router)
app.include_router(customer_router)
app.include_router(sale_router)

# Importar el servidor.
# Garantizar que el servidor de prueba se inicie únicamente si el archivo es ejecutado de forma directa.
# Es decir, si ejecutamos directamente el main.py 
if __name__ == "__main__":
    import uvicorn
    # Va a levantarse y se va a quedar ejecutando hasta que nosotros lo cortemos.
    # Encender el servidor, en la dirección IP y puerto enviados.
    # El reload=True, reinicia el proceso automáticamente con los cambios guardados que tengamos,
    # para que se apliquen los cambios.
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
