import sqlite3

"""Conexion a la BD"""
connection = sqlite3.connect('database.db')


with open('schema.sql') as f:
    connection.executescript(f.read())

cur = connection.cursor()

"""Inicializar BD con valores"""
cur.execute("INSERT INTO credits (cliente, monto,tasa_interes,plazo,fecha_otorgamiento) VALUES (?, ?,?,?,?)",
            ('Jensen Huang', '300000','10','1','2025-09-12')
            )
cur.execute("INSERT INTO credits (cliente, monto,tasa_interes,plazo,fecha_otorgamiento) VALUES (?, ?,?,?,?)",
            ('Sundar Pichai', '30000','20','1','2025-07-10')
            )
cur.execute("INSERT INTO credits (cliente, monto,tasa_interes,plazo,fecha_otorgamiento) VALUES (?, ?,?,?,?)",
            ('Jensen Huang', '30000','20','2','2025-08-13')
            )
cur.execute("INSERT INTO credits (cliente, monto, tasa_interes, plazo, fecha_otorgamiento) VALUES (?, ?,?,?,?)",
            ('Elon Musk', '5000', '15', '3', '2025-08-01'))
cur.execute("INSERT INTO credits (cliente, monto, tasa_interes, plazo, fecha_otorgamiento) VALUES (?, ?,?,?,?)",
            ('Satya Nadella', '750000', '12', '2', '2025-05-20'))
cur.execute("INSERT INTO credits (cliente, monto, tasa_interes, plazo, fecha_otorgamiento) VALUES (?, ?,?,?,?)",
            ('Susan Wojcicki', '10000', '18', '4', '2025-05-15'))
cur.execute("INSERT INTO credits (cliente, monto, tasa_interes, plazo, fecha_otorgamiento) VALUES (?, ?,?,?,?)",
            ('Tim Cook', '12000', '10', '5', '2025-04-10'))
cur.execute("INSERT INTO credits (cliente, monto, tasa_interes, plazo, fecha_otorgamiento) VALUES (?, ?,?,?,?)",
            ('Ginni Rometty', '89000', '14', '2', '2025-02-05'))
cur.execute("INSERT INTO credits (cliente, monto, tasa_interes, plazo, fecha_otorgamiento) VALUES (?, ?,?,?,?)",
            ('Marc Benioff', '60000', '16', '3', '2025-02-25'))

connection.commit()
connection.close()