---
type: Dataset
title: VENDEDORES DE MERCADOS REGISTRADOS POR SEXO, SEGÚN MACRODISTRITO Y DISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VENDEDORES DE MERCADOS REGISTRADOS POR SEXO, SEGÚN
  MACRODISTRITO Y DISTRITO, 2010 - 2021 (p) ((En número)). Fuente: Despacho Alcalde Municipal - Dirección
  Municipal de Gobernabilidad.'
resource: /nodes/c375-vendedores-de-mercados-registrados-por-sexo-segun-macrodistrito-y-dist/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c375-vendedores-de-mercados-registrados-por-sexo-segun-macrodistrito-y-dist/datapackage.yaml
  title: Contrato Frictionless Data Package de VENDEDORES DE MERCADOS REGISTRADOS POR SEXO, SEGÚN MACRODISTRITO
    Y DISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=375&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=375
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c375-vendedores-de-mercados-registrados-por-sexo-segun-macrodistrito-y-dist/datapackage.yaml
    sha256: a468fc35b9e67896da9dd0659bbc90509d113563bfe4497829da57ccbac92f70
  distributions:
  - path: /nodes/c375-vendedores-de-mercados-registrados-por-sexo-segun-macrodistrito-y-dist/data.csv
    sha256: 94f8913388aba3c52b1a00f91354357add59324eb2fb7f0ca383d5effaae23e7
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# VENDEDORES DE MERCADOS REGISTRADOS POR SEXO, SEGÚN MACRODISTRITO Y DISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: VENDEDORES DE MERCADOS REGISTRADOS POR SEXO, SEGÚN MACRODISTRITO Y DISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `375` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Dirección Municipal de Gobernabilidad
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-07T21:33:38.757Z`
- **Registros extraídos:** 320 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c375-vendedores-de-mercados-registrados-por-sexo-segun-macrodistrito-y-dist/datapackage.yaml) y [`data.csv`](../nodes/c375-vendedores-de-mercados-registrados-por-sexo-segun-macrodistrito-y-dist/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c375-vendedores-de-mercados-registrados-por-sexo-segun-macrodistrito-y-dist/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=375&o=c`, API `GET cuadro/375`).
