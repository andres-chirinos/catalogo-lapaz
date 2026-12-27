---
type: Dataset
title: VIAJES DEL ALCALDE AL EXTERIOR DEL PAÍS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VIAJES DEL ALCALDE AL EXTERIOR DEL PAÍS, 2010 - 2021
  (p) ((En número)). Fuente: Despacho Alcalde Municipal - Unidad de Gabinete.'
resource: /nodes/c2-viajes-del-alcalde-al-exterior-del-pais/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c2-viajes-del-alcalde-al-exterior-del-pais/datapackage.yaml
  title: Contrato Frictionless Data Package de VIAJES DEL ALCALDE AL EXTERIOR DEL PAÍS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=2&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=2
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c2-viajes-del-alcalde-al-exterior-del-pais/datapackage.yaml
    sha256: 2cfa1594dfc9db0f31dc50e9b8a2338f510f6ec1f1442690ab121fa91698eaf7
  distributions:
  - path: /nodes/c2-viajes-del-alcalde-al-exterior-del-pais/data.csv
    sha256: 66512dc349ae12ebf849447b8609b5f5bdb7c8e0bee33b38eea16ac9dc1f7ed8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# VIAJES DEL ALCALDE AL EXTERIOR DEL PAÍS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VIAJES DEL ALCALDE AL EXTERIOR DEL PAÍS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `2` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Unidad de Gabinete
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-23T22:02:39.482Z`
- **Registros extraídos:** 15 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c2-viajes-del-alcalde-al-exterior-del-pais/datapackage.yaml) y [`data.csv`](../nodes/c2-viajes-del-alcalde-al-exterior-del-pais/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: El Alcalde de La Paz no realizó ningún viaje durante las gestiones 2021, 2022, 2023 y 2024

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c2-viajes-del-alcalde-al-exterior-del-pais/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=2&o=c`, API `GET cuadro/2`).
