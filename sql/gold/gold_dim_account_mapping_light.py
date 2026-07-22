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
CREATE OR REPLACE TABLE gold_dim_account_mapping_light AS

SELECT

    account_number AS AccountNumber,
    account_name   AS AccountName,
    pl_line        AS PLLine,
    statement_type AS StatementType,
    sort_order     AS SortOrder,
    notes          AS Notes

FROM silver_account_mapping_light

ORDER BY SortOrder, AccountNumber;
""")

print("✅ Created gold_dim_account_mapping_light")

con.close()