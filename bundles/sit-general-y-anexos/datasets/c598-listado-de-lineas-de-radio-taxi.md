---
type: Dataset
title: LISTADO DE LÍNEAS DE RADIO TAXI
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE LÍNEAS DE RADIO TAXI, 2022 (p) (Líneas
  de radio taxi). Fuente: Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Planificación
  y Regulación de la Movilidad.'
resource: /nodes/c598-listado-de-lineas-de-radio-taxi/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c598-listado-de-lineas-de-radio-taxi/datapackage.yaml
  title: Contrato Frictionless Data Package de LISTADO DE LÍNEAS DE RADIO TAXI
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=598&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=598
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c598-listado-de-lineas-de-radio-taxi/datapackage.yaml
    sha256: b3130fe30b467f69fbc0cbd45c8d6ce6d9581ac58d07696d25b4c416d0a06444
  distributions:
  - path: /nodes/c598-listado-de-lineas-de-radio-taxi/data.csv
    sha256: 3c84bf1261f0be014b1b9c1308c7738e846498b833b567020e03025cbfb15bc0
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2022-01-01'
      end: '2022-12-31'
---

# LISTADO DE LÍNEAS DE RADIO TAXI

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE LÍNEAS DE RADIO TAXI, 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `598` (Capítulo 4: Anexos)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Planificación y Regulación de la Movilidad
- **Unidad de medida:** Líneas de radio taxi
- **Última actualización SIT:** `2026-09-11T20:58:35.437Z`
- **Registros extraídos:** 351 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c598-listado-de-lineas-de-radio-taxi/datapackage.yaml) y [`data.csv`](../nodes/c598-listado-de-lineas-de-radio-taxi/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- S.A.: Sociedad Anónima
- S.R.L.: Sociedad de Responsabilidad Limitada

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c598-listado-de-lineas-de-radio-taxi/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=598&o=c`, API `GET cuadro/598`).
