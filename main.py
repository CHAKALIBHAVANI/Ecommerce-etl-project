from etl.extract import extract_from_csv
from etl.transform import transform
from etl.load import load_to_postgres  

def run_etl():
    # Step 1: Extract
    df_raw = extract_from_csv('Data/order.csv')
    print("Data Extracted")
    print(df_raw)

    # Step 2: Transform
    df_clean = transform(df_raw)
    print("Data Transformed")
    print(df_clean)

    # Step 3: Load
    load_to_postgres(df_clean)
    print("Data Loaded to PostgreSQL")

if __name__ == "__main__":
    run_etl()