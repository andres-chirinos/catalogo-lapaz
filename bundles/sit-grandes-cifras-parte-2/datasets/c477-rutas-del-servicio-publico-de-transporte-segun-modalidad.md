---
type: Dataset
title: RUTAS DEL SERVICIO PÚBLICO DE TRANSPORTE SEGÚN MODALIDAD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RUTAS DEL SERVICIO PÚBLICO DE TRANSPORTE SEGÚN MODALIDAD,
  2021 (p) ((En número de rutas)). Fuente: Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección
  de Planificación y Regulación de la Movilidad.'
resource: /nodes/c477-rutas-del-servicio-publico-de-transporte-segun-modalidad/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c477-rutas-del-servicio-publico-de-transporte-segun-modalidad/datapackage.yaml
  title: Contrato Frictionless Data Package de RUTAS DEL SERVICIO PÚBLICO DE TRANSPORTE SEGÚN MODALIDAD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=477&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=477
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c477-rutas-del-servicio-publico-de-transporte-segun-modalidad/datapackage.yaml
    sha256: 4661680c94158bf641d23eb97ef530bc557dc7fdbbf46186157bac250d654d43
  distributions:
  - path: /nodes/c477-rutas-del-servicio-publico-de-transporte-segun-modalidad/data.csv
    sha256: 3cc6677e87f354922956145b8c5c3388cad95c6f5b02d906621b5c086f80c2ec
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2025-12-31'
---

# RUTAS DEL SERVICIO PÚBLICO DE TRANSPORTE SEGÚN MODALIDAD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RUTAS DEL SERVICIO PÚBLICO DE TRANSPORTE SEGÚN MODALIDAD, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `477` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Planificación y Regulación de la Movilidad
- **Unidad de medida:** (En número de rutas)
- **Última actualización SIT:** `2026-09-11T20:58:06.180Z`
- **Registros extraídos:** 25 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c477-rutas-del-servicio-publico-de-transporte-segun-modalidad/datapackage.yaml) y [`data.csv`](../nodes/c477-rutas-del-servicio-publico-de-transporte-segun-modalidad/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Estas rutas de transporte público no incluyen las rutas del Pumakatari ni las del Teleférico
- TRUFI: Taxi de Ruta Fija

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c477-rutas-del-servicio-publico-de-transporte-segun-modalidad/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=477&o=c`, API `GET cuadro/477`).
