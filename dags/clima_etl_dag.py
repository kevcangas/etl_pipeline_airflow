# Ubicación: /opt/airflow/dags/clima_etl_dag.py
from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime

# Definición básica del DAG
default_args = {
    'owner': 'data_engineer',
    'start_date': datetime(2023, 10, 1),
    'retries': 1,
}

with DAG(
    'etl_clima_separado',
    default_args=default_args,
    schedule_interval='@daily',
    catchup=False
) as dag:

    # Tarea 1: Imprimir mensaje (Solo para verificar inicio)
    start_task = BashOperator(
        task_id='inicio_proceso',
        bash_command='echo "Iniciando el DAG de clima..."'
    )

    # Tarea 2: Ejecutar el script de Python externo
    # Aquí es donde ocurre la magia de la separación
    run_etl_script = BashOperator(
        task_id='ejecutar_script_python',
        bash_command="""
            python /opt/airflow/scripts/procesar_clima.py \
            --date {{ ds }} \
            --output /opt/airflow/output
        """
    )

    # Definir dependencias
    start_task >> run_etl_script