---
type: Dataset
title: CANTIDAD DE POLICÍAS DESTINADOS SEGÚN GRADO
description: 'MUNICIPIO DE LA PAZ: CANTIDAD DE POLICÍAS DESTINADOS SEGÚN GRADO, 2021 - 2022 (p) ((En número
  de servidores)). Fuente: Comando Departamental de La Paz - Fuerza Especial de Lucha Contra el Crimen
  - Fuerza Especial de Lucha Contra la Violencia.'
resource: /nodes/c607-cantidad-de-policias-destinados-segun-grado/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c607-cantidad-de-policias-destinados-segun-grado/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE POLICÍAS DESTINADOS SEGÚN GRADO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=607&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=607
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c607-cantidad-de-policias-destinados-segun-grado/datapackage.yaml
    sha256: dacf641eec6bec71a3d09a7cb1824f384c12c4300e8f991510476b43a64f26d2
  distributions:
  - path: /nodes/c607-cantidad-de-policias-destinados-segun-grado/data.csv
    sha256: f03b6cf008a911f6ef346f0b932bff309277aa14c79f3bd61600080ad73421a2
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2024-12-31'
---

# CANTIDAD DE POLICÍAS DESTINADOS SEGÚN GRADO

MUNICIPIO DE LA PAZ: CANTIDAD DE POLICÍAS DESTINADOS SEGÚN GRADO, 2021 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `607` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Comando Departamental de La Paz - Fuerza Especial de Lucha Contra el Crimen - Fuerza Especial de Lucha Contra la Violencia
- **Unidad de medida:** (En número de servidores)
- **Última actualización SIT:** `2025-08-28T19:41:32.235Z`
- **Registros extraídos:** 24 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c607-cantidad-de-policias-destinados-segun-grado/datapackage.yaml) y [`data.csv`](../nodes/c607-cantidad-de-policias-destinados-segun-grado/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c607-cantidad-de-policias-destinados-segun-grado/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=607&o=c`, API `GET cuadro/607`).
