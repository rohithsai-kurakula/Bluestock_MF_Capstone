import sqlite3
conn = sqlite3.connect('db/mutual_funds.db')
queries = open('sql/queries.sql').read().split(';')

for i, q in enumerate(queries, 1):
    q = q.strip()
    if not q:
        continue
    print(f"\n--- Query {i} ---")
    cur = conn.execute(q)
    print([d[0] for d in cur.description])
    for row in cur.fetchall():
        print(row)