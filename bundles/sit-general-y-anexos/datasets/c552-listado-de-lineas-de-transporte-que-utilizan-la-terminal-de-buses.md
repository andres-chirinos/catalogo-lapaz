---
type: Dataset
title: LISTADO DE LÍNEAS DE TRANSPORTE QUE UTILIZAN LA TERMINAL DE BUSES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE LÍNEAS DE TRANSPORTE QUE UTILIZAN LA TERMINAL
  DE BUSES, 2021 (p). Fuente: Entidad Descentralizada Municipal Terminal de Buses La Paz.'
resource: /nodes/c552-listado-de-lineas-de-transporte-que-utilizan-la-terminal-de-buses/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c552-listado-de-lineas-de-transporte-que-utilizan-la-terminal-de-buses/datapackage.yaml
  title: Contrato Frictionless Data Package de LISTADO DE LÍNEAS DE TRANSPORTE QUE UTILIZAN LA TERMINAL
    DE BUSES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=552&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=552
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c552-listado-de-lineas-de-transporte-que-utilizan-la-terminal-de-buses/datapackage.yaml
    sha256: e35fdb6db8c1858561ef9694ff27a7874d0845a27734b60b034b7d64f48a8f19
  distributions:
  - path: /nodes/c552-listado-de-lineas-de-transporte-que-utilizan-la-terminal-de-buses/data.csv
    sha256: 4e76aa551eaa2ec396863a7c6f8ef85ab30c30dcb057735a0c493a171f27b4a5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# LISTADO DE LÍNEAS DE TRANSPORTE QUE UTILIZAN LA TERMINAL DE BUSES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE LÍNEAS DE TRANSPORTE QUE UTILIZAN LA TERMINAL DE BUSES, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `552` (Capítulo 4: Anexos)
- **Fuente institucional:** Entidad Descentralizada Municipal Terminal de Buses La Paz
- **Unidad de medida:** No especificada
- **Última actualización SIT:** `2026-09-10T21:07:44.654Z`
- **Registros extraídos:** 406 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c552-listado-de-lineas-de-transporte-que-utilizan-la-terminal-de-buses/datapackage.yaml) y [`data.csv`](../nodes/c552-listado-de-lineas-de-transporte-que-utilizan-la-terminal-de-buses/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La cantidad de buses con que opera una empresa depende de la cobertura del servicio de transporte. Asimismo la información considera, a las empresas que operan en la terminal Central.
- S.A.: Sociedad Anónima
- S.R.L.: Sociedad de Responsabilidad Limitada
- Ltda.: Limitada

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c552-listado-de-lineas-de-transporte-que-utilizan-la-terminal-de-buses/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=552&o=c`, API `GET cuadro/552`).
