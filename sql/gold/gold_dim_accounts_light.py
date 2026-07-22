import duckdb, os

# Connect
con = duckdb.connect(
    os.path.join(
        os.path.dirname(__file__),
        "..", "..",
        "finance_analytics_light_raw.duckdb"
    )
)

# Create Gold Dimension
con.execute("""
CREATE OR REPLACE TABLE gold_dim_accounts_light AS

SELECT
    account_number AS AccountNumber,
    account_name   AS AccountName,
    account_type   AS AccountType,
    currency       AS AccountCurrency

FROM silver_accounts_light

ORDER BY AccountNumber;
""")

print("✅ Created gold_dim_accounts_light")

con.close()