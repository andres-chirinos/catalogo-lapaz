---
type: Dataset
title: PROMEDIO DE VEHÍCULOS POR LÍNEA DE TRANSPORTE SEGÚN MODALIDAD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROMEDIO DE VEHÍCULOS POR LÍNEA DE TRANSPORTE SEGÚN
  MODALIDAD, 2020 ((En número)). Fuente: Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección
  de Planificación y Regulación de la Movilidad.'
resource: /nodes/c480-promedio-de-vehiculos-por-linea-de-transporte-segun-modalidad/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c480-promedio-de-vehiculos-por-linea-de-transporte-segun-modalidad/datapackage.yaml
  title: Contrato Frictionless Data Package de PROMEDIO DE VEHÍCULOS POR LÍNEA DE TRANSPORTE SEGÚN MODALIDAD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=480&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=480
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c480-promedio-de-vehiculos-por-linea-de-transporte-segun-modalidad/datapackage.yaml
    sha256: d0427267c960e0fd39ff547723d8e8b97109b0f6628361717b482869b91314a2
  distributions:
  - path: /nodes/c480-promedio-de-vehiculos-por-linea-de-transporte-segun-modalidad/data.csv
    sha256: 41a821f95d810a092d7c54c6dd16a488de818f1faaeb94963eb627214f2b44d5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2020-01-01'
      end: '2025-12-31'
---

# PROMEDIO DE VEHÍCULOS POR LÍNEA DE TRANSPORTE SEGÚN MODALIDAD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROMEDIO DE VEHÍCULOS POR LÍNEA DE TRANSPORTE SEGÚN MODALIDAD, 2020.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `480` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Planificación y Regulación de la Movilidad
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T20:59:24.205Z`
- **Registros extraídos:** 30 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c480-promedio-de-vehiculos-por-linea-de-transporte-segun-modalidad/datapackage.yaml) y [`data.csv`](../nodes/c480-promedio-de-vehiculos-por-linea-de-transporte-segun-modalidad/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La cantidad aproximada de parque vehicular considera sólo las rutas con servicio diurno; ya que el servicio nocturno se realiza con los mismos vehiculos, principalmente, los que tienen restriccion vehicular
- (1) Dato promedio, de acuerdo a información de los operadores. Debido a la restricción vehicular, no todos los vehículos operan cada día
- TRUFI: Taxi de Ruta Fija

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c480-promedio-de-vehiculos-por-linea-de-transporte-segun-modalidad/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=480&o=c`, API `GET cuadro/480`).
