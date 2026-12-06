---
type: Dataset
title: GREMIALES EN VÍA PÚBLICA POR UBICACIÓN DEL PUESTO SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GREMIALES EN VÍA PÚBLICA POR UBICACIÓN DEL PUESTO
  SEGÚN MACRODISTRITO, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo Económico
  - Dirección de Actividades Económicas y Mercados.'
resource: /nodes/c384-gremiales-en-via-publica-por-ubicacion-del-puesto-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c384-gremiales-en-via-publica-por-ubicacion-del-puesto-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de GREMIALES EN VÍA PÚBLICA POR UBICACIÓN DEL PUESTO SEGÚN
    MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=384&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=384
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c384-gremiales-en-via-publica-por-ubicacion-del-puesto-segun-macrodistrito/datapackage.yaml
    sha256: 4ef27e424258c3b840f641846405a548119a6f2951e504df4ba35e75681a5143
  distributions:
  - path: /nodes/c384-gremiales-en-via-publica-por-ubicacion-del-puesto-segun-macrodistrito/data.csv
    sha256: b931003ac105d68cb86064def3ec9ac187c27477d2e921595c5789ad510a8ad1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# GREMIALES EN VÍA PÚBLICA POR UBICACIÓN DEL PUESTO SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GREMIALES EN VÍA PÚBLICA POR UBICACIÓN DEL PUESTO SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `384` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Económico - Dirección de Actividades Económicas y Mercados
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-09T21:48:47.674Z`
- **Registros extraídos:** 112 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c384-gremiales-en-via-publica-por-ubicacion-del-puesto-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c384-gremiales-en-via-publica-por-ubicacion-del-puesto-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: A partir de la gestión 2021 no se realizan altas de registro gremial
- (1) Se refiere a los puestos que estan en la acera donde el frente del puesto está hacia la pared de alguna vivienda
- (2) Se refiere a los puestos de venta ubicado en plena vía pública. Ej. Puestos de venta Huyustus y ferias zonales
- (3) Se refiere a los puestos de venta ubicados por lo general en plazas o parques
- (4) Se refiere a los puestos que se apoyan en la pared y/o el frente del puesto apunta hacia la calzada de alguna vivienda
- (5) Se refiere a los puestos de venta que por su ubicación son dificiles de clasificar

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c384-gremiales-en-via-publica-por-ubicacion-del-puesto-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=384&o=c`, API `GET cuadro/384`).
