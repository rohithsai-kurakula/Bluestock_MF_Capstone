import sqlite3
c = sqlite3.connect('db/mutual_funds.db')
for (name,) in c.execute("SELECT name FROM sqlite_master WHERE type='table'"):
    cols = [x[1] for x in c.execute(f'PRAGMA table_info({name})')]
    print(name, cols)