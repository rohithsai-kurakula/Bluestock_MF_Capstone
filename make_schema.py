import sqlite3
con=sqlite3.connect("data/db/bluestock_mf.db")
rows=con.execute("SELECT sql FROM sqlite_master WHERE sql IS NOT NULL").fetchall()
open("sql/schema.sql","w").write(";\n\n".join(r[0] for r in rows)+";")
print("schema tables:",len(rows))