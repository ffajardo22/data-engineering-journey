# ETL Pipeline with PySpark and Docker 

This project simulates a real world data engineering environment, moving data from a production database (OLTP) to a data warehouse (OLAP) for analytics.

##  Technologies used
* **Python & PySpark:** Data transformation and type handling.
* **Docker & Docker Compose:** Orchestration of PostgreSQL containers.
* **PostgreSQL:** Source and destination storage.

## 🏗️ Architecture
1. **db_production (Port 5433):** Container holding the raw data.
2. **ETL Process:** PySpark script that normalises names, corrects data types and extracts dates.
3. **db_analitica (Port 5434):** Final container with data cleaned and ready for Business Intelligence.

## How to run it
1. Start the containers: `docker-compose up -d`
2. Load initial data: `python scripts/seed_data.py`
3. Run the pipeline: `python scripts/etl.py`