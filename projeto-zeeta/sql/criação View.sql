CREATE VIEW vw_dashboard_vendas AS

SELECT

data,

estado,

cidade,

produto,

categoria,

vendedor,

status,

canal_de_venda,

forma_de_pagamento,

quantidade,

valor_total,

lucro

FROM vendas;