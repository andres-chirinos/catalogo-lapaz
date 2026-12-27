---
type: Dataset
title: PUENTES VEHICULARES REFACCIONADOS SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PUENTES VEHICULARES REFACCIONADOS SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número de puentes)). Fuente: Secretaría Municipal de Infraestructura Pública.'
resource: /nodes/c191-puentes-vehiculares-refaccionados-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c191-puentes-vehiculares-refaccionados-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PUENTES VEHICULARES REFACCIONADOS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=191&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=191
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c191-puentes-vehiculares-refaccionados-segun-macrodistrito/datapackage.yaml
    sha256: 8f044e5d2ac4e775a241103b0d9e1f0c6c6ddf956d417f7dcfd1ba1835e446fa
  distributions:
  - path: /nodes/c191-puentes-vehiculares-refaccionados-segun-macrodistrito/data.csv
    sha256: 37eea6bae51a3a75ee1de51fbc0702e93a39eba27f358c5a3be9b8a270221b84
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PUENTES VEHICULARES REFACCIONADOS SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PUENTES VEHICULARES REFACCIONADOS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `191` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública
- **Unidad de medida:** (En número de puentes)
- **Última actualización SIT:** `2026-11-10T13:53:17.416Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c191-puentes-vehiculares-refaccionados-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c191-puentes-vehiculares-refaccionados-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) No se refaccionaron puentes vehiculares debido a la pandemia por COVID-19
- (2) Se intervino el puente sobre la Av. Kantutani, asi como la primera etapa el puente Broncini en el Macrodistrito Zongo
- (3) Se procede a la entrega definitiva del puente Broncini en el Macrodistrito Zongo

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c191-puentes-vehiculares-refaccionados-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=191&o=c`, API `GET cuadro/191`).
