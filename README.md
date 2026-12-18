# Evaluación de estudiantes (Flask)

## Archivos
- `app.py`: aplicación Flask y algoritmo de evaluación.
- `templates/index.html`: formulario, tabla y resumen.
- `requirements.txt`: dependencias para instalar y desplegar.
- `gunicorn.conf.py`: configura Gunicorn para escuchar en el puerto definido por `PORT`.

## Probar localmente
1. Instala Python 3.10 o posterior.
2. Abre una terminal en la carpeta del proyecto.
3. (Opcional, recomendado) crea y activa un entorno virtual:
   - Windows: `py -m venv .venv` y `.venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv .venv` y `source .venv/bin/activate`
4. Instala dependencias: `pip install -r requirements.txt`
5. Inicia la aplicación: `python app.py`
6. Abre `http://127.0.0.1:5000` en el navegador.

También puedes probar el servidor de producción con `gunicorn app:app`. El archivo `gunicorn.conf.py` configura automáticamente la dirección `0.0.0.0` y utiliza la variable `PORT` (por defecto 8000 en pruebas locales). Abre `http://127.0.0.1:8000` si ejecutas el comando sin definir PORT.

## Publicar más adelante en Render
1. Sube estos archivos a un repositorio de GitHub.
2. En Render, crea un **New Web Service** y conecta el repositorio.
3. Selecciona Python como entorno.
4. Build Command: `pip install -r requirements.txt`
5. Start Command: `gunicorn app:app`
6. Crea el servicio. Render proporciona la variable de entorno `PORT`; la aplicación también la lee cuando se ejecuta directamente con `python app.py`.

No se usan rutas absolutas ni archivos de una computadora específica.

## Reglas implementadas
- Asistencia menor a 75 %: reprueba por faltas.
- Con asistencia suficiente, promedio de medio y fin menor a 4: reprueba por notas.
- Promedio inicial de 7 o más: aprueba.
- Promedio desde 4 y menor a 7: requiere recuperación; promedio final = (promedio inicial + recuperación) / 2. Aprueba si el nuevo promedio es 7 o más.

La opción **Agregar otro estudiante** representa la respuesta `S` del algoritmo. Al terminar de ingresar estudiantes, simplemente no agregues otro; el resumen permanece visible. Las notas se validan en escala de 0 a 10 y la asistencia de 0 a 100.


## Nota sobre el funcionamiento del formulario
La evaluación y la actualización de la tabla se realizan directamente en la página
con JavaScript, sin una petición `fetch` a una ruta adicional. Esto evita el error
"Failed to fetch" cuando el navegador no puede alcanzar un endpoint. Flask sigue
sirviendo la página y el proyecto conserva el punto de entrada `app:app` para Render.


## Pregunta para continuar (S/N)
Después de registrar cada estudiante aparecen dos opciones:
- **Sí, agregar otro (S):** permite ingresar al siguiente estudiante.
- **No, finalizar (N):** termina el registro, bloquea el formulario y deja visible el resumen final.
