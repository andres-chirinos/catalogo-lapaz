---
type: Dataset
title: ACCIDENTES DE TRABAJO SEGÚN UNIDADES DE MAYOR RIESGO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACCIDENTES DE TRABAJO SEGÚN UNIDADES DE MAYOR RIESGO,
  2010 - 2022 (p) ((En número)). Fuente: Secretaría Municipal de Administracion y Finanzas - Dirección
  de Gestión de Recursos Humanos.'
resource: /nodes/c71-accidentes-de-trabajo-segun-unidades-de-mayor-riesgo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c71-accidentes-de-trabajo-segun-unidades-de-mayor-riesgo/datapackage.yaml
  title: Contrato Frictionless Data Package de ACCIDENTES DE TRABAJO SEGÚN UNIDADES DE MAYOR RIESGO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=71&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=71
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c71-accidentes-de-trabajo-segun-unidades-de-mayor-riesgo/datapackage.yaml
    sha256: 9851c370d2b2896065b7857700bfc9b65f8a9b78a325e42b0331899026c26bae
  distributions:
  - path: /nodes/c71-accidentes-de-trabajo-segun-unidades-de-mayor-riesgo/data.csv
    sha256: 93edc7a9201b957856d74e018cbab581d66298ea8523db7e254be40205f629fb
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ACCIDENTES DE TRABAJO SEGÚN UNIDADES DE MAYOR RIESGO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACCIDENTES DE TRABAJO SEGÚN UNIDADES DE MAYOR RIESGO, 2010 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `71` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administracion y Finanzas - Dirección de Gestión de Recursos Humanos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-21T23:31:42.589Z`
- **Registros extraídos:** 224 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c71-accidentes-de-trabajo-segun-unidades-de-mayor-riesgo/datapackage.yaml) y [`data.csv`](../nodes/c71-accidentes-de-trabajo-segun-unidades-de-mayor-riesgo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Otros incorpora a: Secretaría Municipal de Gestión Ambiental, Secretaria Municipal de Finanzas, Agencia de Cooperación, Secretaria Ejecutiva Municipal y Despacho del Alcalde Municipal
- (2) En 2022 denominada como Programa Barrios de Verdad y de Mil Colores, a partir de 2023 es denominada como Agencia por el Bien Común
- (3) En 2022 para optimizar el trabajo de la Secretaría de Movilidad es fusionada a la Secretaría Municipal de Seguridad Ciudadana denominándose Secretaría de Movilidad y Seguridad Ciudadana
- (4) En 2024 la Secretaria Municipal Gestión Integral de Riesgos es denominada como Secretaria Municipal de Resiliencia y Gestión de Vulnerabilidades

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c71-accidentes-de-trabajo-segun-unidades-de-mayor-riesgo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=71&o=c`, API `GET cuadro/71`).
