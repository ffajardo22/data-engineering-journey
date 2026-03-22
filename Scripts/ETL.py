from pyspark.sql import SparkSession
import re
from pyspark.sql.functions import col, to_date, year, month, dayofmonth

# 1. Configuración con el Driver de Postgres
spsession = SparkSession.builder \
    .appName('DataEngineeringProject') \
    .config("spark.jars.packages", "org.postgresql:postgresql:42.6.0") \
    .getOrCreate()

# 2. EXTRACCIÓN (De la DB de origen puerto 5433)
print(">>> Extrayendo datos desde db_produccion (Postgres)...")
df = spsession.read \
    .format("jdbc") \
    .option("url", "jdbc:postgresql://localhost:5433/ventas_prod") \
    .option("dbtable", "sales_raw") \
    .option("user", "usuarios_prod") \
    .option("password", "password_prod") \
    .option("driver", "org.postgresql.Driver") \
    .load()


# 3. TRANSFORMACIÓN
def normalize(column_name):
    column_name = re.sub(r'[^\w\s]', '', column_name) 
    column_name = re.sub(r'\s+', '_', column_name) 
    return column_name.lower()

# Normalizamos nombres de columnas
df = df.toDF(*[normalize(c) for c in df.columns])

# Cambiamos tipos de datos y extraemos fechas
df = df.withColumn("date", to_date(col("date"), "yyyy-MM-dd")) \
    .withColumn("year", year(col("date"))) \
    .withColumn("month", month(col("date"))) \
    .withColumn("day", dayofmonth(col("date")))

# Casteo de tipos numéricos
df = df.withColumn("transaction_id", col("transaction_id").cast("integer")) \
       .withColumn("age", col("age").cast("integer")) \
       .withColumn("quantity", col("quantity").cast("integer")) \
       .withColumn("price_per_unit", col("price_per_unit").cast("float")) \
       .withColumn("total_amount", col("total_amount").cast("float"))

df.show(5)

# 4. CARGA (A la DB de destino puerto 5434)
print(">>> Cargando datos en el Data Warehouse (db_analitica)...")
df.write \
    .format("jdbc") \
    .option("url", "jdbc:postgresql://localhost:5434/data_warehouse") \
    .option("dbtable", "sales_transformed") \
    .option("user", "usuarios_data") \
    .option("password", "password_data") \
    .option("driver", "org.postgresql.Driver") \
    .mode("overwrite") \
    .save()

print(">>> ¡Proceso completado exitosamente!")