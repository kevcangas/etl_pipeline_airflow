# Ubicación: /opt/airflow/scripts/procesar_clima.py
import sys
import argparse
import pandas as pd
import random # Simulamos una API con random

def run_etl(fecha_ejecucion, destino):
    print(f"--- Iniciando proceso para la fecha: {fecha_ejecucion} ---")
    
    # 1. Extracción (Simulada)
    print("Extrayendo datos...")
    data = [
        {"city": "CDMX", "temp": random.randint(20, 30), "date": fecha_ejecucion},
        {"city": "Bogota", "temp": random.randint(10, 20), "date": fecha_ejecucion},
        {"city": "Buenos Aires", "temp": random.randint(15, 25), "date": fecha_ejecucion}
    ]
    
    # 2. Transformación (Logica de negocio)
    print("Transformando datos...")
    df = pd.DataFrame(data)
    df['temp_farenheit'] = (df['temp'] * 9/5) + 32
    
    # 3. Carga (Guardar en CSV)
    filename = f"{destino}/clima_{fecha_ejecucion}.csv"
    df.to_csv(filename, index=False)
    print(f"Datos guardados exitosamente en: {filename}")

if __name__ == "__main__":
    # Configurar argumentos para recibir variables desde Airflow
    parser = argparse.ArgumentParser()
    parser.add_argument("--date", required=True, help="Fecha de ejecución (YYYY-MM-DD)")
    parser.add_argument("--output", required=True, help="Carpeta de destino")
    
    args = parser.parse_args()
    
    run_etl(args.date, args.output)