# data-pipeline-sql-python

Simple ETL pipeline: CSV → transform (pandas) → MySQL

## Tech
- Python, pandas, SQLAlchemy (mysql+pymysql)
- MySQL (docker)
- Docker / docker-compose
- pytest for tests
- GitHub Actions for CI

## Setup (local)
1. Copy sample env:
```bash
cp .env.example .env
```
2. Create venv and install:
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
3. Ensure MySQL running on host (or use Docker below), update `.env` if needed.
4. Run:
```bash
python src/pipeline.py
```

## Setup (Docker)
```bash
docker-compose up --build
```
This will start MySQL and run the pipeline inside the container.

## Run tests
```bash
pytest -q
```

## Add your data
Replace `data/transactions_sample.csv` with your CSV or change `CSV_PATH` in `.env`.

## Notes & next steps
- Add incremental loads (record watermark) for real-time pipelines.
- Switch to chunked processing for very large CSVs.
- Replace pandas with Spark for large-scale processing.
- Add more robust error handling, retries, logging, and monitoring.
