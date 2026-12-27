---
type: Dataset
title: APOYO DE LA GUARDIA MUNICIPAL EN LOS CASOS ATENDIDOS POR LA POLICÍA BOLIVIANA U OTRAS ORGANIZACIONES
  CIVILES O PÚBLICAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COMUNICACIÓN PARA LA ATENCIÓN POR LA POLICÍA BOLIVIANA,
  2015 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Movilidad y Seguridad Ciudadana - Unidad
  de la Guardia Municipal.'
resource: /nodes/c470-apoyo-de-la-guardia-municipal-en-los-casos-atendidos-por-la-policia-bo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c470-apoyo-de-la-guardia-municipal-en-los-casos-atendidos-por-la-policia-bo/datapackage.yaml
  title: Contrato Frictionless Data Package de APOYO DE LA GUARDIA MUNICIPAL EN LOS CASOS ATENDIDOS POR
    LA POLICÍA BOLIVIANA U OTRAS ORGANIZACIONES CIVILES O PÚBLICAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=470&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=470
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c470-apoyo-de-la-guardia-municipal-en-los-casos-atendidos-por-la-policia-bo/datapackage.yaml
    sha256: 3c0c4a5ddc1911e846180fed12ed1ae6fe443ee44554ca1a18f989d1f10910ff
  distributions:
  - path: /nodes/c470-apoyo-de-la-guardia-municipal-en-los-casos-atendidos-por-la-policia-bo/data.csv
    sha256: 5f91cd550824c8d5b9fb8a4c19dcd2bf2a457c4e74b048e2aba4fb99428dba6d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2025-12-31'
---

# APOYO DE LA GUARDIA MUNICIPAL EN LOS CASOS ATENDIDOS POR LA POLICÍA BOLIVIANA U OTRAS ORGANIZACIONES CIVILES O PÚBLICAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COMUNICACIÓN PARA LA ATENCIÓN POR LA POLICÍA BOLIVIANA, 2015 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `470` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Unidad de la Guardia Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-10T20:05:50.981Z`
- **Registros extraídos:** 99 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c470-apoyo-de-la-guardia-municipal-en-los-casos-atendidos-por-la-policia-bo/datapackage.yaml) y [`data.csv`](../nodes/c470-apoyo-de-la-guardia-municipal-en-los-casos-atendidos-por-la-policia-bo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Estas acciones se refieren a la comunicación que realiza el personal de la Unidad de la Guardia Municipal a unidades policiales para que atiendan las diferentes situaciones o hechos que son de competencia de la Policía Boliviana y otras entidades públicas

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c470-apoyo-de-la-guardia-municipal-en-los-casos-atendidos-por-la-policia-bo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=470&o=c`, API `GET cuadro/470`).
