CREATE TABLE credits (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente TEXT NOT NULL,
    monto REAL NOT NULL,
    tasa_interes REAL NOT NULL,
    plazo INTEGER NOT NULL,
    fecha_otorgamiento TEXT NOT NULL
        CHECK (
            fecha_otorgamiento GLOB '[0-9][0-9][0-9][0-9]-[0-1][0-9]-[0-3][0-9]'
        )

);