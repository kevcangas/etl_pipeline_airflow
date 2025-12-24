# 🌦️ Airflow ETL Pipeline: Simulador de Clima

Este proyecto implementa un pipeline ETL (Extracción, Transformación y Carga) orquestado por **Apache Airflow** corriendo sobre **Docker**.

El objetivo es demostrar buenas prácticas de Ingeniería de Datos, específicamente la **separación de responsabilidades** entre la capa de orquestación (DAGs) y la capa de ejecución (Scripts de Python independientes).

## 📋 Descripción del Flujo

El pipeline simula un proceso diario que:
1.  **Extrae:** Genera datos aleatorios de temperatura para tres ciudades (CDMX, Bogotá, Buenos Aires).
2.  **Transforma:** Calcula la temperatura en Fahrenheit utilizando `pandas`.
3.  **Carga:** Guarda los resultados en archivos `.csv` particionados por fecha en la carpeta local `output/`.

## 🛠️ Arquitectura y Tecnologías

* **Apache Airflow (2.9.1):** Orquestador de tareas.
* **Docker & Docker Compose:** Contenerización del entorno.
* **PostgreSQL 13:** Base de datos de metadatos (Backend de Airflow).
* **Python & Pandas:** Lógica de transformación de datos.
* **LocalExecutor:** Ejecutor configurado para correr tareas en paralelo dentro del mismo contenedor.

### Estructura del Proyecto

```text

├── dags/
│   └── clima_etl_dag.py       # Definición del DAG (Orquestación)
├── scripts/
│   └── procesar_clima.py      # Lógica del ETL (Ejecución)
├── output/
│   └── clima_2025-12-23.csv   # Resultados generados
├── docker-compose.yaml        # Orquestación de contenedores
├── Dockerfile                 # Imagen personalizada con pandas/requests
├── requirements.txt           # Dependencias de Python
└── .gitignore

```

## 🚀 Instalación y Ejecución

### Prerrequisitos

* Docker Desktop instalado y corriendo.
* Git Bash (recomendado para Windows) o terminal Linux/Mac.

### Pasos

1. **Clonar el repositorio:**
```bash
git clone <tu-repositorio>
cd <nombre-carpeta>
```


2. **Construir la imagen personalizada:**
Este paso instala las librerías definidas en `requirements.txt` (pandas, requests) dentro de la imagen de Airflow.
```bash
docker-compose build
```


3. **Iniciar los servicios:**
```bash
docker-compose up -d
```


*Nota: El servicio `postgres` incluye un healthcheck. Los contenedores de Airflow esperarán automáticamente a que la base de datos esté saludable antes de iniciar.*
4. **Acceder a la Interfaz Web:**
* **URL:** [http://localhost:8080](https://www.google.com/search?q=http://localhost:8080)
* **Usuario:** `admin`
* **Contraseña:** `admin`



## ⚙️ Detalles Técnicos

### 1. Separación de Lógica (BashOperator)

A diferencia de los enfoques tradicionales que incrustan código Python dentro del DAG, este proyecto utiliza el `BashOperator` para invocar scripts externos.

* **DAG (`clima_etl_dag.py`):** Solo se encarga de programar la tarea y pasar parámetros (como la fecha `{{ ds }}`).
* **Script (`procesar_clima.py`):** Recibe argumentos vía `argparse`, procesa los datos y es completamente agnóstico a Airflow. Esto facilita el **Unit Testing** del script sin necesidad de levantar el orquestador.

### 2. Persistencia de Datos

El archivo `docker-compose.yaml` utiliza volúmenes para mapear directorios locales al contenedor:

* `./dags`: Para carga dinámica de nuevos flujos.
* `./output`: Para que los archivos CSV generados dentro del contenedor sean accesibles en tu máquina host.

## 🧪 Probando el Pipeline

1. Entra a la UI de Airflow.
2. Activa el DAG `etl_clima_separado` (toggle a ON).
3. Ejecuta el DAG manualmente con el botón "Trigger DAG" (botón Play).
4. Una vez finalizado (verde), verifica tu carpeta local `output/`. Deberías ver un archivo nuevo:
```text
clima_YYYY-MM-DD.csv
```



## 🛑 Detener el entorno

Para detener y eliminar los contenedores:

```bash
docker-compose down
```