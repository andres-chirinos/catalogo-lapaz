---
type: Dataset
title: NUEVAS INTERSECCIONES SEMAFORIZADAS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NUEVAS INTERSECCIONES SEMAFORIZADAS SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Infraestructura Pública - Dirección de
  Mantenimiento.'
resource: /nodes/c475-nuevas-intersecciones-semaforizadas-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c475-nuevas-intersecciones-semaforizadas-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de NUEVAS INTERSECCIONES SEMAFORIZADAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=475&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=475
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c475-nuevas-intersecciones-semaforizadas-segun-macrodistrito/datapackage.yaml
    sha256: b96c5220789e677addf7a7570c6b7aa8ad30dc91e3a7765ccafc260c4eb552ba
  distributions:
  - path: /nodes/c475-nuevas-intersecciones-semaforizadas-segun-macrodistrito/data.csv
    sha256: 2c8c4819eaec08ca9b19e6a249e17caa2dbf9e20c59726971a4fc76360d7cf35
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# NUEVAS INTERSECCIONES SEMAFORIZADAS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NUEVAS INTERSECCIONES SEMAFORIZADAS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `475` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-30T13:15:05.863Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c475-nuevas-intersecciones-semaforizadas-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c475-nuevas-intersecciones-semaforizadas-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) No se instalaron semáforos nuevos en el macrodistrito San Antonio, solo se adicionaron dos nuevas instalaciones, el resto son sustituciones

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c475-nuevas-intersecciones-semaforizadas-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=475&o=c`, API `GET cuadro/475`).
