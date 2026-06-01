CREATE TABLE producao (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_maquinas TEXT NOT NULL,
    turno TEXT NOT NULL,
    placas_produzidas INTEGER NOT NULL,
    data DATE NOT NULL
);