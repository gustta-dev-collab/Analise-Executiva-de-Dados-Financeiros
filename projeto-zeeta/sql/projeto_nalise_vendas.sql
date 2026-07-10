CREATE TABLE vendas (

    id SERIAL PRIMARY KEY,

    data DATE,

    cliente VARCHAR(100),

    produto VARCHAR(100),

    categoria VARCHAR(50),

    marca VARCHAR(50),

    vendedor VARCHAR(80),

    estado VARCHAR(2),

    quantidade INT,

    valor_unitario NUMERIC(10,2),

    desconto NUMERIC(10,2),

    valor_total NUMERIC(10,2),

    forma_pagamento VARCHAR(30)

);