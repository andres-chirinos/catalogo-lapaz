---
type: Dataset
title: LISTADO DE LÍNEAS DE TRANSPORTE QUE UTILIZAN LA TERMINAL DE BUSES MINASA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE LÍNEAS DE TRANSPORTE QUE UTILIZAN LA TERMINAL
  DE BUSES MINASA, 2021 (p). Fuente: Entidad Descentralizada Municipal Terminal de Buses La Paz - Terminal
  de Buses Minasa.'
resource: /nodes/c545-listado-de-lineas-de-transporte-que-utilizan-la-terminal-de-buses-mina/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c545-listado-de-lineas-de-transporte-que-utilizan-la-terminal-de-buses-mina/datapackage.yaml
  title: Contrato Frictionless Data Package de LISTADO DE LÍNEAS DE TRANSPORTE QUE UTILIZAN LA TERMINAL
    DE BUSES MINASA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=545&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=545
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c545-listado-de-lineas-de-transporte-que-utilizan-la-terminal-de-buses-mina/datapackage.yaml
    sha256: 17e044434a0c45cb13be5dd754981e48e779d127a77cafaa83ee340a294c5f07
  distributions:
  - path: /nodes/c545-listado-de-lineas-de-transporte-que-utilizan-la-terminal-de-buses-mina/data.csv
    sha256: 61438ba9963688133156476d34038d55c8d20f9225d6d0cf1245344b257f09f7
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# LISTADO DE LÍNEAS DE TRANSPORTE QUE UTILIZAN LA TERMINAL DE BUSES MINASA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE LÍNEAS DE TRANSPORTE QUE UTILIZAN LA TERMINAL DE BUSES MINASA, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `545` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz - Terminal de Buses Minasa
- **Unidad de medida:** No especificada
- **Última actualización SIT:** `2026-09-11T15:58:22.021Z`
- **Registros extraídos:** 358 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c545-listado-de-lineas-de-transporte-que-utilizan-la-terminal-de-buses-mina/datapackage.yaml) y [`data.csv`](../nodes/c545-listado-de-lineas-de-transporte-que-utilizan-la-terminal-de-buses-mina/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La cantidad de vehículos con que opera una empresa depende de la cobertura del servicio de transporte

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c545-listado-de-lineas-de-transporte-que-utilizan-la-terminal-de-buses-mina/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=545&o=c`, API `GET cuadro/545`).
