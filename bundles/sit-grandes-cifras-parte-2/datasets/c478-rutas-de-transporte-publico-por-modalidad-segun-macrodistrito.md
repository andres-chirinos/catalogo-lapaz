---
type: Dataset
title: RUTAS DE TRANSPORTE PÚBLICO POR MODALIDAD SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RUTAS DE TRANSPORTE PÚBLICO POR MODALIDAD SEGÚN MACRODISTRITO,
  2021 (p) ((En número de rutas)). Fuente: Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección
  de Planificación y Regulación de la Movilidad.'
resource: /nodes/c478-rutas-de-transporte-publico-por-modalidad-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c478-rutas-de-transporte-publico-por-modalidad-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de RUTAS DE TRANSPORTE PÚBLICO POR MODALIDAD SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=478&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=478
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c478-rutas-de-transporte-publico-por-modalidad-segun-macrodistrito/datapackage.yaml
    sha256: b04818f6fa0f5c40116938ad7e6c6ef61b765b57d87f527bfb5d36070b1d668d
  distributions:
  - path: /nodes/c478-rutas-de-transporte-publico-por-modalidad-segun-macrodistrito/data.csv
    sha256: 88d744e25fee922cfcc9e0c062aae2cbd69ed7935cd4b79ce664b528ee11e832
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# RUTAS DE TRANSPORTE PÚBLICO POR MODALIDAD SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RUTAS DE TRANSPORTE PÚBLICO POR MODALIDAD SEGÚN MACRODISTRITO, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `478` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Planificación y Regulación de la Movilidad
- **Unidad de medida:** (En número de rutas)
- **Última actualización SIT:** `2026-09-22T19:17:07.130Z`
- **Registros extraídos:** 35 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c478-rutas-de-transporte-publico-por-modalidad-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c478-rutas-de-transporte-publico-por-modalidad-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Se debe considera que una ruta puede pasar por más de un Macrodistrito
- TRUFI: Taxi de Ruta Fija

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c478-rutas-de-transporte-publico-por-modalidad-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=478&o=c`, API `GET cuadro/478`).
