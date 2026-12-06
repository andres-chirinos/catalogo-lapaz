---
type: Dataset
title: TRANSMISIONES INSTITUCIONALES REALIZADAS MEDIANTE REDES SOCIALES POR MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TRANSMISIONES INSTITUCIONALES REALIZADAS POR REDES
  SOCIALES 2017 - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección de Comunicación.'
resource: /nodes/c22-transmisiones-institucionales-realizadas-mediante-redes-sociales-por-me/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c22-transmisiones-institucionales-realizadas-mediante-redes-sociales-por-me/datapackage.yaml
  title: Contrato Frictionless Data Package de TRANSMISIONES INSTITUCIONALES REALIZADAS MEDIANTE REDES
    SOCIALES POR MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=22&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=22
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c22-transmisiones-institucionales-realizadas-mediante-redes-sociales-por-me/datapackage.yaml
    sha256: 1a9f7d4a7f6eca2fc1aebe08f9af3576d795e0b6831fdb6a4c374221c19a7504
  distributions:
  - path: /nodes/c22-transmisiones-institucionales-realizadas-mediante-redes-sociales-por-me/data.csv
    sha256: abdafc6a27b1a54279c7fe84cafd358643ee854a4a55a3e1ea00b39b995aad5b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2017-01-01'
      end: '2025-12-31'
---

# TRANSMISIONES INSTITUCIONALES REALIZADAS MEDIANTE REDES SOCIALES POR MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: TRANSMISIONES INSTITUCIONALES REALIZADAS POR REDES SOCIALES 2017 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `22` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección de Comunicación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-11T22:16:32.304Z`
- **Registros extraídos:** 108 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c22-transmisiones-institucionales-realizadas-mediante-redes-sociales-por-me/datapackage.yaml) y [`data.csv`](../nodes/c22-transmisiones-institucionales-realizadas-mediante-redes-sociales-por-me/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c22-transmisiones-institucionales-realizadas-mediante-redes-sociales-por-me/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=22&o=c`, API `GET cuadro/22`).
