SELECT

forma_de_pagamento,

COUNT(*) AS quantidade

FROM vendas

GROUP BY forma_de_pagamento

ORDER BY quantidade DESC;