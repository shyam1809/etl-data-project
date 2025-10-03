from extract import extract
from transform import transform
from load import load
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s %(levelname)s %(message)s')

def main():
    logging.info("Starting ETL pipeline")
    df_raw = extract()
    logging.info(f"Extracted {len(df_raw)} rows")
    df_clean = transform(df_raw)
    logging.info(f"After transform: {len(df_clean)} rows")
    load(df_clean)
    logging.info("Load complete")

if __name__ == "__main__":
    main()
