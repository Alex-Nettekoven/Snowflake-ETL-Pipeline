import pandas as pd
from faker import Faker
import random
from datetime import datetime, timedelta

# Initialize the Faker generator for creating fake data
fake = Faker()

# --- 1. Generate Customer Data ---
def create_customers(num_customers):
    """Generates a DataFrame of fake customer data."""
    customers = []
    for i in range(1, num_customers + 1):
        customers.append({
            'CUSTOMER_ID': i,
            'FIRST_NAME': fake.first_name(),
            'LAST_NAME': fake.last_name(),
            'EMAIL': fake.email()
        })
    return pd.DataFrame(customers)

# --- 2. Generate Product Data ---
def create_products(num_products):
    """Generates a DataFrame of fake product data."""
    products = []
    product_categories = ['Electronics', 'Home Goods', 'Apparel', 'Books', 'Sports']
    for i in range(1, num_products + 1):
        products.append({
            'PRODUCT_ID': 100 + i,  # Start product IDs from 101
            'PRODUCT_NAME': fake.word().capitalize() + ' ' + fake.word().capitalize(),
            'CATEGORY': random.choice(product_categories),
            'PRICE': round(random.uniform(10.50, 2500.99), 2)
        })
    return pd.DataFrame(products)

# --- 3. Generate Sales Data ---
def create_sales(num_sales, customers_df, products_df):
    """Generates a DataFrame of fake sales transactions."""
    sales = []
    # Get lists of valid customer and product IDs to choose from
    customer_ids = customers_df['CUSTOMER_ID'].tolist()
    product_ids = products_df['PRODUCT_ID'].tolist()
    
    for i in range(1, num_sales + 1):
        # Pick a random customer and product for this sale
        customer_id = random.choice(customer_ids)
        product_id = random.choice(product_ids)
        
        # Get the price of the chosen product
        product_price = products_df.loc[products_df['PRODUCT_ID'] == product_id, 'PRICE'].iloc[0]
        
        quantity = random.randint(1, 5)
        total_sale_amount = round(quantity * product_price, 2)
        
        # Generate a random date in the last year
        sale_date = fake.date_time_between(start_date='-1y', end_date='now').strftime('%Y-%m-%d')

        sales.append({
            'SALE_ID': 1000 + i, # Start sale IDs from 1001
            'CUSTOMER_ID': customer_id,
            'PRODUCT_ID': product_id,
            'SALE_DATE': sale_date,
            'QUANTITY': quantity,
            'TOTAL_SALE_AMOUNT': total_sale_amount
        })
    return pd.DataFrame(sales)

# --- Main execution block ---
if __name__ == "__main__":
    # Define how many records you want to generate
    NUM_CUSTOMERS = 100
    NUM_PRODUCTS = 50
    NUM_SALES = 500

    # Generate the data by calling our functions
    print("Generating customer data...")
    customer_df = create_customers(NUM_CUSTOMERS)
    
    print("Generating product data...")
    product_df = create_products(NUM_PRODUCTS)

    print("Generating sales data...")
    sales_df = create_sales(NUM_SALES, customer_df, product_df)

    # Save the data to CSV files in a 'raw_data' subfolder
    # It's good practice to keep raw data organized
    import os
    if not os.path.exists('raw_data'):
        os.makedirs('raw_data')

    print("Saving data to CSV files...")
    customer_df.to_csv('raw_data/customers.csv', index=False)
    product_df.to_csv('raw_data/products.csv', index=False)
    sales_df.to_csv('raw_data/sales.csv', index=False)

    print("\nData generation complete!")
    print(f"-> {NUM_CUSTOMERS} customers saved to 'raw_data/customers.csv'")
    print(f"-> {NUM_PRODUCTS} products saved to 'raw_data/products.csv'")
    print(f"-> {NUM_SALES} sales saved to 'raw_data/sales.csv'")
