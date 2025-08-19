import pandas as pd
import snowflake.connector
from snowflake.connector.pandas_tools import write_pandas
import os
from dotenv import load_dotenv

# Load the environment variables from the .env file
load_dotenv()

# --- SECURELY GET CREDENTIALS FROM ENVIRONMENT VARIABLES ---
SNOWFLAKE_USER = os.getenv('SNOWFLAKE_USER')
SNOWFLAKE_PASSWORD = os.getenv('SNOWFLAKE_PASSWORD')
SNOWFLAKE_ACCOUNT = os.getenv('SNOWFLAKE_ACCOUNT')
SNOWFLAKE_WAREHOUSE = 'COMPUTE_WH'
SNOWFLAKE_DATABASE = 'SALES_DW'
SNOWFLAKE_SCHEMA = 'SALES_SCHEMA'

def check_credentials():
    """Checks if all required Snowflake credentials are set."""
    if not all([SNOWFLAKE_USER, SNOWFLAKE_PASSWORD, SNOWFLAKE_ACCOUNT]):
        print("ERROR: One or more Snowflake environment variables are not set.")
        print("Please create a .env file and set SNOWFLAKE_USER, SNOWFLAKE_PASSWORD, and SNOWFLAKE_ACCOUNT.")
        return False
    return True

def get_snowflake_conn():
    """Establishes a connection to Snowflake."""
    try:
        conn = snowflake.connector.connect(
            user=SNOWFLAKE_USER,
            password=SNOWFLAKE_PASSWORD,
            account=SNOWFLAKE_ACCOUNT,
            warehouse=SNOWFLAKE_WAREHOUSE,
            database=SNOWFLAKE_DATABASE,
            schema=SNOWFLAKE_SCHEMA
        )
        print("Snowflake connection successful!")
        return conn
    except Exception as e:
        print(f"Error connecting to Snowflake: {e}")
        return None

def load_csv_to_snowflake(conn, file_path, table_name):
    """Loads a CSV file into a specified Snowflake table."""
    try:
        print(f"Reading data from {file_path}...")
        df = pd.read_csv(file_path)
        
        df.columns = [col.upper() for col in df.columns]
        
        print(f"Loading data into Snowflake table: {table_name}...")
        success, nchunks, nrows, _ = write_pandas(
            conn=conn,
            df=df,
            table_name=table_name.upper(),
            auto_create_table=False,
            overwrite=False
        )
        print(f"Successfully loaded {nrows} rows into {table_name}.")
    except Exception as e:
        print(f"Error loading data into {table_name}: {e}")

# --- Main execution block ---
if __name__ == "__main__":
    if check_credentials():
        connection = get_snowflake_conn()

        if connection:
            files_to_load = {
                'raw_data/customers.csv': 'DIM_CUSTOMER',
                'raw_data/products.csv': 'DIM_PRODUCT',
                'raw_data/sales.csv': 'FACT_SALES'
            }

            for path, table in files_to_load.items():
                load_csv_to_snowflake(connection, path, table)
            
            connection.close()
            print("Snowflake connection closed.")
