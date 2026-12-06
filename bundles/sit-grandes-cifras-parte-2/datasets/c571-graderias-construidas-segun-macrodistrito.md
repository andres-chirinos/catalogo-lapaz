---
type: Dataset
title: GRADERÍAS CONSTRUIDAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GRADERÍAS CONSTRUIDAS SEGÚN MACRODISTRITO, 2010 -
  2021 (p) ((En número de obras)). Fuente: Subalcaldías.'
resource: /nodes/c571-graderias-construidas-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c571-graderias-construidas-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de GRADERÍAS CONSTRUIDAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=571&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=571
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c571-graderias-construidas-segun-macrodistrito/datapackage.yaml
    sha256: 993ea542919bec2f5807ca08cf7f3f129d94d053716250db594ce1f36ee0fc70
  distributions:
  - path: /nodes/c571-graderias-construidas-segun-macrodistrito/data.csv
    sha256: 78c25673502253c749975b971af28a274626cc3fde5f7e910f658233359ae16a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# GRADERÍAS CONSTRUIDAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GRADERÍAS CONSTRUIDAS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `571` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Subalcaldías
- **Unidad de medida:** (En número de obras)
- **Última actualización SIT:** `2026-09-11T22:24:48.918Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c571-graderias-construidas-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c571-graderias-construidas-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Para la gestión 2013, la cuantificación del número de graderías construidas incluye las intervenciones realizadas por el Programa Barrios de Verdad y de Mil Colores
- Nota: Desde la gestión 2022 se consideran las obras con actas de recepción definitiva

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c571-graderias-construidas-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=571&o=c`, API `GET cuadro/571`).
