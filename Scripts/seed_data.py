import pandas as pd
from sqlalchemy import create_engine

# 1. Configuración de la conexión a la DB de Origen (Puerto 5433)
# Formato: postgresql://usuario:password@host:puerto/nombre_db
DB_URL = "postgresql://usuarios_prod:password_prod@localhost:5433/ventas_prod"

def cargar_datos_iniciales():
    try:
        # Crear el motor de conexión
        engine = create_engine(DB_URL)
        
        # 2. Leer el CSV de Kaggle
        print("Leyendo archivo CSV...")
        df = pd.read_csv('retail_sales_dataset.csv')
        
        # 3. Cargar a la base de datos
        # 'if_exists=replace' creará la tabla automáticamente si no existe
        print("Cargando datos a db_produccion (Bronze Layer)...")
        df.to_sql('sales_raw', engine, if_exists='replace', index=False)
        
        print("¡Éxito! Los datos están en la base de datos de origen.")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    cargar_datos_iniciales()