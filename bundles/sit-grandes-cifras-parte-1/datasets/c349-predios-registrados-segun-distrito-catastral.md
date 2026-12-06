---
type: Dataset
title: PREDIOS REGISTRADOS SEGÚN DISTRITO CATASTRAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PREDIOS REGISTRADOS SEGÚN DISTRITO CATASTRAL, 2010
  - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Planificación - Autoridad Catastral Municipal.'
resource: /nodes/c349-predios-registrados-segun-distrito-catastral/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c349-predios-registrados-segun-distrito-catastral/datapackage.yaml
  title: Contrato Frictionless Data Package de PREDIOS REGISTRADOS SEGÚN DISTRITO CATASTRAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=349&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=349
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c349-predios-registrados-segun-distrito-catastral/datapackage.yaml
    sha256: 67ff082b4af0344af0d776d38cabe831f2317cee497ac6020c6541cbf119066a
  distributions:
  - path: /nodes/c349-predios-registrados-segun-distrito-catastral/data.csv
    sha256: 35f431047e1e1c9d11f67246af7f949acd145ac6b198347ac987dadb069ed329
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PREDIOS REGISTRADOS SEGÚN DISTRITO CATASTRAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PREDIOS REGISTRADOS SEGÚN DISTRITO CATASTRAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `349` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Autoridad Catastral Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T14:38:27.165Z`
- **Registros extraídos:** 672 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c349-predios-registrados-segun-distrito-catastral/datapackage.yaml) y [`data.csv`](../nodes/c349-predios-registrados-segun-distrito-catastral/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- SIT: Sistema de Información Territorial
- SERCAT: Servicio de Catastro

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c349-predios-registrados-segun-distrito-catastral/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=349&o=c`, API `GET cuadro/349`).
