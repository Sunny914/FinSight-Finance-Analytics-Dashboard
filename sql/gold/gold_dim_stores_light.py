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
CREATE OR REPLACE TABLE gold_dim_stores_light AS

SELECT

    store_code AS StoreCode,
    store_name AS StoreName,
    store_type AS StoreType,
    country    AS Country,
    region     AS Region

FROM silver_stores_light

ORDER BY StoreCode;
""")

print("✅ Created gold_dim_stores_light")

con.close()