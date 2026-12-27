---
type: Dataset
title: HORAS DE MAQUINARIA EJECUTADAS SEGÚN ÁREA ORGANIZACIONAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: HORAS DE MAQUINARIA EJECUTADAS SEGÚN ÁREA ORGANIZACIONAL,
  2010 - 2021 (p) ((En número de horas)). Fuente: Entidad Descentralizada Municipal de Maquinaria y Equipo.'
resource: /nodes/c532-horas-de-maquinaria-ejecutadas-segun-area-organizacional/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c532-horas-de-maquinaria-ejecutadas-segun-area-organizacional/datapackage.yaml
  title: Contrato Frictionless Data Package de HORAS DE MAQUINARIA EJECUTADAS SEGÚN ÁREA ORGANIZACIONAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=532&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=532
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c532-horas-de-maquinaria-ejecutadas-segun-area-organizacional/datapackage.yaml
    sha256: e93a91440e8f3986bc333af618dc15dbce7bc7fe7f2f132bac5d9b300fa1c8c5
  distributions:
  - path: /nodes/c532-horas-de-maquinaria-ejecutadas-segun-area-organizacional/data.csv
    sha256: c2f8d170e3657b66d232c2603b64863c843805cdd33ca759d61469a87854f3f5
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# HORAS DE MAQUINARIA EJECUTADAS SEGÚN ÁREA ORGANIZACIONAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: HORAS DE MAQUINARIA EJECUTADAS SEGÚN ÁREA ORGANIZACIONAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `532` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Entidad Descentralizada Municipal de Maquinaria y Equipo
- **Unidad de medida:** (En número de horas)
- **Última actualización SIT:** `2026-09-11T15:23:01.308Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c532-horas-de-maquinaria-ejecutadas-segun-area-organizacional/datapackage.yaml) y [`data.csv`](../nodes/c532-horas-de-maquinaria-ejecutadas-segun-area-organizacional/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Por reestructuración institucional, desde 2010 la Oficialía Mayor Técnica pasó a denominarse Oficialía Mayor de Infraestructura Pública OMIP
- (2) A partir de la gestión 2015 se cambiaron de nombre las Oficialías por Secretarías y se crearon nuevas unidades organizacionales dentro del GAMLP
- (3) Datos proporcionados por la Entidad Descentralizada Municipal de Maquinaria y Equipo (EDMME) desde que inició sus operaciones el 1 de mayo de 2018
- (4) Para la gestión, 2024 a raíz de la tormenta histórica registrada, la EDMME incrementó de manera significativa las horas de maquinaria para la atención de la emergencias
- (5) En la gestión 2025 de acuerdo a MOF se denominan Autoridad Ambiental Municipal y Centro Municipal de Faeno

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c532-horas-de-maquinaria-ejecutadas-segun-area-organizacional/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=532&o=c`, API `GET cuadro/532`).
