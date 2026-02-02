select * from stats_pokemon;


SELECT 
    tipo, 
    ROUND(AVG(ataque), 2) AS media_ataque
FROM (
    -- Pega todos os tipos da primeira coluna
    SELECT tipo_1 AS tipo, ataque FROM stats_pokemon
    UNION ALL
    -- Pega todos os tipos da segunda coluna, ignorando os nulos
    SELECT tipo_2 AS tipo, ataque FROM stats_pokemon WHERE tipo_2 IS NOT NULL
) AS tipos_unificados
GROUP BY tipo
ORDER BY media_ataque DESC;




SELECT 
    CASE 
        WHEN tipo_2 IS NULL THEN tipo_1 
        ELSE LEAST(tipo_1, tipo_2) || ' / ' || GREATEST(tipo_1, tipo_2)
    END AS combinacao_tipos,
    ROUND(AVG(ataque), 2) AS media_ataque,
    COUNT(*) AS quantidade
FROM stats_pokemon
GROUP BY combinacao_tipos
ORDER BY media_ataque DESC;

















