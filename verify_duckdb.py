from pathlib import Path
import duckdb

root = Path(__file__).resolve().parent
print('root=', root)
db_path = root / 'finance_analytics_light_raw.duckdb'
print('db_path=', db_path)
print('exists=', db_path.exists())

con = duckdb.connect(str(db_path))
try:
    tables = con.execute("SELECT table_name FROM information_schema.tables WHERE table_schema='main' AND table_name='bronze_account_mapping_light'").fetchall()
    print('table_exists=', bool(tables))
    if tables:
        count = con.execute('SELECT COUNT(*) FROM bronze_account_mapping_light').fetchone()[0]
        print('row_count=', count)
        print('sample_rows=')
        for row in con.execute('SELECT * FROM bronze_account_mapping_light LIMIT 5').fetchall():
            print(row)
finally:
    con.close()
