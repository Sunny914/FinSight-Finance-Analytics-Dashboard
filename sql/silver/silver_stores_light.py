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
CREATE OR REPLACE TABLE silver_stores_light AS
SELECT
    s.store_code,
    TRIM(s.store_name) AS store_name,
    UPPER(TRIM(s.store_type)) AS store_type,
    g.country,
    g.region
FROM bronze_stores_light s
LEFT JOIN bronze_geography_light g
    ON s.store_code = g.store_code;
""")

print("✅ Created silver_stores_light")

con.close()