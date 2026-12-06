---
type: Dataset
title: PROCESOS PENALES SEGÚN ESTADO DE SITUACIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESOS PENALES SEGÚN ESTADO DE SITUACIÓN, 2010
  - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos.'
resource: /nodes/c7-procesos-penales-segun-estado-de-situacion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c7-procesos-penales-segun-estado-de-situacion/datapackage.yaml
  title: Contrato Frictionless Data Package de PROCESOS PENALES SEGÚN ESTADO DE SITUACIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=7&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=7
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c7-procesos-penales-segun-estado-de-situacion/datapackage.yaml
    sha256: 708917b3d8286eeecf3743da21df1881af7732093f62a4f111fda3238abfaa0b
  distributions:
  - path: /nodes/c7-procesos-penales-segun-estado-de-situacion/data.csv
    sha256: 2cf0b76e7855871ae57ad9957e93b1c2aac5420cb7fc9c2be301d485f6768352
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PROCESOS PENALES SEGÚN ESTADO DE SITUACIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROCESOS PENALES SEGÚN ESTADO DE SITUACIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `7` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección General de Asuntos Jurídicos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-24T20:08:53.473Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c7-procesos-penales-segun-estado-de-situacion/datapackage.yaml) y [`data.csv`](../nodes/c7-procesos-penales-segun-estado-de-situacion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La Dirección de Procesos Jurisdiccionales, solo puede patrocinar procesos en contra del Alcalde o funcionarios municipales que se encuentren en desempeño de su cargo dentro del GAMLP. Es por ello que las cantidades de los procesos en curso varían año tras año, no siendo estos el resultado de la suma o resta de los procesos resueltos y/o apelados
- Nota 2: La resolución de los procesos jurídicos no tiene tiempo determinado
- (1) Información recabada del informe GAMLP-DGAJ Nº 004/2023

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c7-procesos-penales-segun-estado-de-situacion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=7&o=c`, API `GET cuadro/7`).
