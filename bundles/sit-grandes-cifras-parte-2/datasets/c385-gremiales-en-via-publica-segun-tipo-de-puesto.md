---
type: Dataset
title: GREMIALES EN VÍA PÚBLICA SEGÚN TIPO DE PUESTO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GREMIALES EN VÍA PÚBLICA SEGÚN TIPO DE PUESTO, 2010
  - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo Económico - Dirección de Actividades
  Económicas y Mercados.'
resource: /nodes/c385-gremiales-en-via-publica-segun-tipo-de-puesto/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c385-gremiales-en-via-publica-segun-tipo-de-puesto/datapackage.yaml
  title: Contrato Frictionless Data Package de GREMIALES EN VÍA PÚBLICA SEGÚN TIPO DE PUESTO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=385&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=385
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c385-gremiales-en-via-publica-segun-tipo-de-puesto/datapackage.yaml
    sha256: 811afd8917506b447f6880056b0741007daa5c1151b6a43f983d9d25d108f499
  distributions:
  - path: /nodes/c385-gremiales-en-via-publica-segun-tipo-de-puesto/data.csv
    sha256: bd98f23723630cea026c11d5cc68e5bf2cedf719bef423161908f529fa0bd87d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# GREMIALES EN VÍA PÚBLICA SEGÚN TIPO DE PUESTO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GREMIALES EN VÍA PÚBLICA SEGÚN TIPO DE PUESTO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `385` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Económico - Dirección de Actividades Económicas y Mercados
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T16:01:21.714Z`
- **Registros extraídos:** 496 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c385-gremiales-en-via-publica-segun-tipo-de-puesto/datapackage.yaml) y [`data.csv`](../nodes/c385-gremiales-en-via-publica-segun-tipo-de-puesto/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: A partir de la gestión 2021 no se realizan las altas de registro gremial

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c385-gremiales-en-via-publica-segun-tipo-de-puesto/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=385&o=c`, API `GET cuadro/385`).
