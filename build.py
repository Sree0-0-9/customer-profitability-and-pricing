from pathlib import Path
import random, csv, sqlite3
root = Path(__file__).resolve().parent
db = sqlite3.connect(':memory:')
db.executescript((root/'economics.sql').read_text())
rng=random.Random(214)
for n in range(1,31):
    channel=['Trade','Retail','Distributor'][n%3]
    for j in range(rng.randint(17,54)):
        units=rng.randint(3,16) if n%5==0 else rng.randint(12,50)
        value=units*2450
        discount=round(value*(.19 if n%5==0 else rng.choice([.03,.07,.10,.15])))
        db.execute('INSERT INTO orders VALUES(?,?,?,?,?,?,?,?,?)',
             (f'P{n:02}-{j:03}',f'C{n:02}',channel,units,value,discount,units*rng.randint(1390,1630),
              rng.randint(3100,6600) if n%5==0 else rng.randint(1200,3100),rng.randint(300,1600)))
for view in ['orders','economics']:
    query=db.execute('SELECT * FROM '+view+' ORDER BY 1')
    with (root/(view+'.csv')).open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow([d[0] for d in query.description])
        writer.writerows(query)
assert db.execute('SELECT sum(list_cents-discount_cents-goods_cents-freight_cents-service_cents) FROM orders').fetchone()[0]==db.execute('SELECT round(sum(contribution)*100) FROM economics').fetchone()[0]
print(db.execute('SELECT sum(visits),sum(revenue),sum(contribution),sum(contribution<0) FROM economics').fetchone())
print(db.execute('SELECT customer,visits,units,revenue,contribution,margin FROM economics ORDER BY contribution LIMIT 3').fetchall())
