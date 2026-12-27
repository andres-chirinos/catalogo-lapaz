---
type: Dataset
title: RADIO MUNICIPAL LA PAZ - PROGRAMAS RADIALES DIFUNDIDOS POR MES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RADIO MUNICIPAL LA PAZ - PROGRAMAS RADIALES DIFUNDIDOS,
  SEGÚN MES, 2016 - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección de Comunicación.'
resource: /nodes/c23-radio-municipal-la-paz-programas-radiales-difundidos-por-mes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c23-radio-municipal-la-paz-programas-radiales-difundidos-por-mes/datapackage.yaml
  title: Contrato Frictionless Data Package de RADIO MUNICIPAL LA PAZ - PROGRAMAS RADIALES DIFUNDIDOS
    POR MES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=23&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=23
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c23-radio-municipal-la-paz-programas-radiales-difundidos-por-mes/datapackage.yaml
    sha256: bfde40774b5fefd52fcf65cf38f1ad7e436ba644523fd84e5f2e5025059fdf48
  distributions:
  - path: /nodes/c23-radio-municipal-la-paz-programas-radiales-difundidos-por-mes/data.csv
    sha256: e0dbdeadb0a675b990ae4db41b391f62b33e1f7be07bcf8c886a29179c0b0979
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2016-01-01'
      end: '2025-12-31'
---

# RADIO MUNICIPAL LA PAZ - PROGRAMAS RADIALES DIFUNDIDOS POR MES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RADIO MUNICIPAL LA PAZ - PROGRAMAS RADIALES DIFUNDIDOS, SEGÚN MES, 2016 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `23` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección de Comunicación
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-03T22:33:02.459Z`
- **Registros extraídos:** 108 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c23-radio-municipal-la-paz-programas-radiales-difundidos-por-mes/datapackage.yaml) y [`data.csv`](../nodes/c23-radio-municipal-la-paz-programas-radiales-difundidos-por-mes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La emisión de los programas de la Radio Municipal comenzó a partir del día que fue presentada en acto oficial el 4 de julio de 2016
- Nota 2: A partir de la gestión 2024 a Radio Municipal dejó de funcionar por cuestiones técnicas por lo que los programas radiales se trasladaron a los estudios de Radio Fides
- Nota 3. Dados 2025 según FORMULARIO PLAN ESTRATÉGICO INSTITUCIONAL PEI 2021-2055 DEL GAMLP de 25 de febrero de 2026 - CB 11789

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c23-radio-municipal-la-paz-programas-radiales-difundidos-por-mes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=23&o=c`, API `GET cuadro/23`).
