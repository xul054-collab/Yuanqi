"""把 data/ 下的 CSV 导入 SQLite（yq.db），并运行 sql/analysis.sql 中的查询。"""
import glob, os, sqlite3
import pandas as pd

con = sqlite3.connect("yq.db")
for f in glob.glob("data/*.csv"):
    pd.read_csv(f).to_sql(os.path.basename(f)[:-4], con, if_exists="replace", index=False)

sql = open("sql/analysis.sql", encoding="utf-8").read()
for q in [s for s in sql.split(";") if "SELECT" in s]:
    print(pd.read_sql(q, con).to_string(index=False), "\n")
