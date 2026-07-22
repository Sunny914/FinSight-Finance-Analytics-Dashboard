from pathlib import Path

import duckdb
import pandas as pd

# Paths
base_dir = Path(__file__).resolve().parent
root_dir = base_dir.parent.parent

db_path = root_dir / "finance_analytics_light_raw.duckdb"
excel_path = root_dir / "data" / "account_mapping_light.xlsx"

# Read Excel
df_mapping_raw = pd.read_excel(excel_path)

# Connect
con = duckdb.connect(db_path)

# Register DataFrame
con.register("df_account_mapping_raw", df_mapping_raw)

# Create bronze table
con.execute("""
CREATE OR REPLACE TABLE bronze_account_mapping_light AS
SELECT *
FROM df_account_mapping_raw;
""")

print("✅ Created bronze_account_mapping_light from Excel")

con.close()