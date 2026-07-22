import duckdb, os

# Connect
con = duckdb.connect(
    os.path.join(
        os.path.dirname(__file__),
        "..", "..",
        "finance_analytics_light_raw.duckdb"
    )
)

# Create bronze table
con.execute("""
CREATE OR REPLACE TABLE bronze_geography_light AS
SELECT
    store_code,
    country,
    region
FROM raw__geography_light;
""")

print("✅ Created bronze_geography_light")

con.close()