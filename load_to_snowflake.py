import pandas as pd
import snowflake.connector
from snowflake.connector.pandas_tools import write_pandas

# --- IMPORTANT: REPLACE WITH YOUR SNOWFLAKE CREDENTIALS ---
# In a real project, use a secure way to store these, like environment variables or a config file.
SNOWFLAKE_USER = 'ABISHEK'
SNOWFLAKE_PASSWORD = 'Abishek21122002'
SNOWFLAKE_ACCOUNT = 'CESBIXR-NB42432' # e.g., xy12345.us-east-1
SNOWFLAKE_WAREHOUSE = 'COMPUTE_WH' # Default warehouse
SNOWFLAKE_DATABASE = 'SALES_DW'
SNOWFLAKE_SCHEMA = 'SALES_SCHEMA'

def get_snowflake_conn():
    """Establishes a connection to Snowflake."""
    try:
        conn = snowflake.connector.connect(
            user='ABISHEK',
            password='Abishek21122002',
            account='CESBIXR-NB42432',
            warehouse='COMPUTE_WH',
            database='SALES_DW',
            schema='SALES_SCHEMA'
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
        
        # Make column names uppercase to match Snowflake's default behavior
        df.columns = [col.upper() for col in df.columns]
        
        print(f"Loading data into Snowflake table: {table_name}...")
        success, nchunks, nrows, _ = write_pandas(
            conn=conn,
            df=df,
            table_name=table_name.upper(),
            auto_create_table=False, # We already created the tables
            overwrite=False # Append data
        )
        print(f"Successfully loaded {nrows} rows into {table_name}.")
    except Exception as e:
        print(f"Error loading data into {table_name}: {e}")

# --- Main execution block ---
if __name__ == "__main__":
    # Establish connection
    connection = get_snowflake_conn()

    if connection:
        # Define file paths and table names
        # The order is important: load dimensions before facts
        files_to_load = {
            'raw_data/customers.csv': 'DIM_CUSTOMER',
            'raw_data/products.csv': 'DIM_PRODUCT',
            'raw_data/sales.csv': 'FACT_SALES'
        }

        # Loop through and load each file
        for path, table in files_to_load.items():
            load_csv_to_snowflake(connection, path, table)
        
        # Close the connection
        connection.close()
        print("Snowflake connection closed.")
