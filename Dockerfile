FROM apache/airflow:2.9.1

# Copiamos el archivo de requerimientos al contenedor
COPY requirements.txt /requirements.txt

# Instalamos las librerías extra
# El usuario 'airflow' ya está activo en la imagen base, así que usamos pip install --user
# o simplemente pip install, ya que el path está configurado.
RUN pip install --no-cache-dir -r /requirements.txt