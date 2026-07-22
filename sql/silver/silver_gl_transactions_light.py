import duckdb, os

# Connect
con = duckdb.connect(
    os.path.join(
        os.path.dirname(__file__),
        "..", "..",
        "finance_analytics_light_raw.duckdb"
    )
)

# Create silver table
con.execute("""
CREATE OR REPLACE TABLE silver_gl_transactions_light AS
SELECT
    transaction_id,
    STRFTIME(transaction_date, '%d.%m.%Y') AS transaction_date,
    store_code,
    account_number,
    amount_local,
    UPPER(TRIM(currency)) AS currency,
    document_number,
    TRIM(description) AS description
FROM bronze_gl_transactions_light;
""")

print("✅ Created silver_gl_transactions_light")

con.close()