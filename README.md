# End-to-End Sales Data Warehouse with Snowflake & Python

## Project Overview
This project demonstrates a complete, end-to-end ETL (Extract, Transform, Load) pipeline. It simulates the process of taking raw sales data from an e-commerce system, processing it, and loading it into a structured cloud data warehouse built in Snowflake. This project showcases skills in Python, SQL, ETL processes, and cloud data platforms.

## Architecture
The pipeline follows these steps:
1.  **Data Generation**: A Python script (`generate_data.py`) creates realistic raw data for customers, products, and sales transactions, saving them as CSV files.
2.  **Data Staging**: The raw CSV files are stored locally.
3.  **ETL and Loading**: A second Python script (`load_to_snowflake.py`) connects to Snowflake, reads the CSV files, and loads them into the pre-defined star schema tables.
4.  **Data Warehousing**: The final, structured data is stored in Snowflake in a star schema, ready for analytics and business intelligence.

## Technologies Used
-   **Python**: For data generation and the ETL pipeline orchestration.
    -   *Pandas*: For data manipulation.
    -   *Faker*: For generating mock data.
    -   *Snowflake Connector for Python*: For connecting to and loading data into Snowflake.
    -   *python-dotenv*: For securely managing credentials.
-   **SQL**: For defining the data warehouse schema in Snowflake.
-   **Snowflake**: As the cloud data warehouse.
-   **Git/GitHub**: For version control and project sharing.

## How to Run This Project
1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd <your-repo-name>
    ```
2.  **Set up a Python virtual environment:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
3.  **Install the required libraries:**
    ```bash
    pip install -r requirements.txt
    ```
4.  **Configure Your Credentials (Secure Method):**
    -   Create a new file in the main project folder named `.env`.
    -   Add your Snowflake credentials to this file in the following format:
        ```
        SNOWFLAKE_USER="YOUR_USERNAME"
        SNOWFLAKE_PASSWORD="YOUR_PASSWORD"
        SNOWFLAKE_ACCOUNT="YOUR_ACCOUNT_IDENTIFIER"
        ```
    -   The `.gitignore` file is already configured to keep this file from being uploaded to GitHub.
5.  **Generate the raw data:**
    ```bash
    python3 generate_data.py
    ```
6.  **Set up the Snowflake Warehouse:**
    -   Log in to your Snowflake account.
    -   Run the SQL commands in the `snowflake_setup.sql` file (you should create this file and paste the SQL code into it) to create the database, schema, and tables.
7.  **Run the ETL pipeline:**
    ```bash
    python3 load_to_snowflake.py
    ```
8.  **Verify the data:**
    -   Log in to Snowflake and run `SELECT` queries on your tables to see the loaded data.
