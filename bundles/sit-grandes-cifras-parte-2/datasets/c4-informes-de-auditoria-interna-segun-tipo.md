---
type: Dataset
title: INFORMES DE AUDITORÍA INTERNA SEGÚN TIPO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INFORMES DE AUDITORÍA INTERNA SEGÚN TIPO, 2010 -
  2021 (p) ((En número de informes emitidos)). Fuente: Despacho Alcalde Municipal - Auditoría Interna.'
resource: /nodes/c4-informes-de-auditoria-interna-segun-tipo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c4-informes-de-auditoria-interna-segun-tipo/datapackage.yaml
  title: Contrato Frictionless Data Package de INFORMES DE AUDITORÍA INTERNA SEGÚN TIPO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=4&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=4
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c4-informes-de-auditoria-interna-segun-tipo/datapackage.yaml
    sha256: 688cb60bb2dfa94536551ea0e3c4d6a4f85cf2c3c5cfef29b503247ea3a3df6c
  distributions:
  - path: /nodes/c4-informes-de-auditoria-interna-segun-tipo/data.csv
    sha256: 0b761093ecaccb2d6ca528eb7e0cb5e28b1f9ab04eb12ecbb45b5313cc8352c9
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INFORMES DE AUDITORÍA INTERNA SEGÚN TIPO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INFORMES DE AUDITORÍA INTERNA SEGÚN TIPO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `4` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Auditoría Interna
- **Unidad de medida:** (En número de informes emitidos)
- **Última actualización SIT:** `2026-10-22T22:35:51.566Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c4-informes-de-auditoria-interna-segun-tipo/datapackage.yaml) y [`data.csv`](../nodes/c4-informes-de-auditoria-interna-segun-tipo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Se consideran los informes circunstanciados y Notas Administrativas como el producto de los Informes de Relevamiento de Información

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c4-informes-de-auditoria-interna-segun-tipo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=4&o=c`, API `GET cuadro/4`).
