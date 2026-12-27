---
type: Dataset
title: PLATAFORMAS CONSTRUIDAS Y REPARADAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PLATAFORMAS CONSTRUIDAS Y REPARADAS SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Planificación - Línea Base de Inversión
  Histórica.'
resource: /nodes/c446-plataformas-construidas-y-reparadas-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c446-plataformas-construidas-y-reparadas-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PLATAFORMAS CONSTRUIDAS Y REPARADAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=446&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=446
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c446-plataformas-construidas-y-reparadas-segun-macrodistrito/datapackage.yaml
    sha256: 7b7bae3dcc1b928f7e723dccc7697a0d5ad0599f1b81e7a49f85df6994af5bd1
  distributions:
  - path: /nodes/c446-plataformas-construidas-y-reparadas-segun-macrodistrito/data.csv
    sha256: cf2618558d079b97504be253d73c6005eb205e7939f1971ad7baa91cad2be8f5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PLATAFORMAS CONSTRUIDAS Y REPARADAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PLATAFORMAS CONSTRUIDAS Y REPARADAS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `446` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Línea Base de Inversión Histórica
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-12T15:26:52.352Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c446-plataformas-construidas-y-reparadas-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c446-plataformas-construidas-y-reparadas-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Plataformas se refiere a una superficie horizontal plana, descubierta y elevada, construida sobre un armazón en el suelo u otra superficie mayor, que sirve de apoyo o base para algo

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c446-plataformas-construidas-y-reparadas-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=446&o=c`, API `GET cuadro/446`).
