# El laberinto

Juego web desarrollado con Python y Flask. Recorre doce salas, elige los pasadizos sobre las imágenes y encuentra la salida antes de que se agote el tiempo.

## Ejecutar en local

Con Python 3.12 instalado, desde la carpeta del proyecto:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

Abre http://127.0.0.1:5000/ para iniciar la partida. En Windows, activa el entorno con `venv\Scripts\activate`.

## Configuración

La variable de entorno `SECRET_KEY` permite establecer una clave de sesión persistente. Si no está definida, se genera una clave aleatoria al arrancar; las sesiones anteriores dejarán de ser válidas tras reiniciar. No guardes claves reales en el repositorio.

## Estructura

- `app.py`: rutas y lógica del juego.
- `templates/`: páginas de las salas y derrota.
- `static/`: imágenes, estilos y JavaScript.
