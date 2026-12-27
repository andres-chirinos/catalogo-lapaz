---
type: Dataset
title: GREMIALES CON PUESTOS DE VENTA MODERNIZADOS (1) SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GREMIALES CON PUESTOS DE VENTA MODERNIZADOS (1) SEGÚN
  MACRODISTRITO, 2010 - 2021 (p) ((En número de puestos)). Fuente: Despacho Alcalde Municipal - Dirección
  Municipal de Gobernabilidad.'
resource: /nodes/c381-gremiales-con-puestos-de-venta-modernizados-1-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c381-gremiales-con-puestos-de-venta-modernizados-1-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de GREMIALES CON PUESTOS DE VENTA MODERNIZADOS (1) SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=381&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=381
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c381-gremiales-con-puestos-de-venta-modernizados-1-segun-macrodistrito/datapackage.yaml
    sha256: edb6039b3802649b3a23cfe181fd76e1ac490edea2f2a2b2dd9829ca729eb200
  distributions:
  - path: /nodes/c381-gremiales-con-puestos-de-venta-modernizados-1-segun-macrodistrito/data.csv
    sha256: e040289d9113bede1915af8ab26398f4c97643053e3fc37977debbf03c76938c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# GREMIALES CON PUESTOS DE VENTA MODERNIZADOS (1) SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: GREMIALES CON PUESTOS DE VENTA MODERNIZADOS (1) SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `381` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección Municipal de Gobernabilidad
- **Unidad de medida:** (En número de puestos)
- **Última actualización SIT:** `2026-09-07T21:42:03.040Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c381-gremiales-con-puestos-de-venta-modernizados-1-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c381-gremiales-con-puestos-de-venta-modernizados-1-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: A partir del año 2014 se dio prioridad a otras acciones
- (1) La modernización, consiste en construir puestos de venta homogéneos y en armonía con el mobiliario urbano

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c381-gremiales-con-puestos-de-venta-modernizados-1-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=381&o=c`, API `GET cuadro/381`).
