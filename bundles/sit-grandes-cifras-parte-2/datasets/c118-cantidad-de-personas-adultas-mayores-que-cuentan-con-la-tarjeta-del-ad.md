---
type: Dataset
title: CANTIDAD DE PERSONAS ADULTAS MAYORES QUE CUENTAN CON LA TARJETA DEL ADULTO MAYOR
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE PERSONAS ADULTAS MAYORES QUE CUENTAN
  CON LA TARJETA DEL ADULTO MAYOR, 2014 - 2021 (p) ((En número de personas)). Fuente: Secretaria Municipal
  de Desarrollo Humano -Dirección de Atención Social Integral -Unidad del Adulto Mayor.'
resource: /nodes/c118-cantidad-de-personas-adultas-mayores-que-cuentan-con-la-tarjeta-del-ad/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c118-cantidad-de-personas-adultas-mayores-que-cuentan-con-la-tarjeta-del-ad/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE PERSONAS ADULTAS MAYORES QUE CUENTAN CON LA
    TARJETA DEL ADULTO MAYOR
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=118&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=118
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c118-cantidad-de-personas-adultas-mayores-que-cuentan-con-la-tarjeta-del-ad/datapackage.yaml
    sha256: 19762331d6a370ae010a5b7873a85b476d38b07fa28bcba65e5849df7f06a978
  distributions:
  - path: /nodes/c118-cantidad-de-personas-adultas-mayores-que-cuentan-con-la-tarjeta-del-ad/data.csv
    sha256: 462c75e74e05833bb4ffb6ba156ea2cdd9c71c6088940bf3e1ded988327b42eb
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2014-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE PERSONAS ADULTAS MAYORES QUE CUENTAN CON LA TARJETA DEL ADULTO MAYOR

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE PERSONAS ADULTAS MAYORES QUE CUENTAN CON LA TARJETA DEL ADULTO MAYOR, 2014 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `118` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad del Adulto Mayor
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-09-30T14:30:37.693Z`
- **Registros extraídos:** 120 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c118-cantidad-de-personas-adultas-mayores-que-cuentan-con-la-tarjeta-del-ad/datapackage.yaml) y [`data.csv`](../nodes/c118-cantidad-de-personas-adultas-mayores-que-cuentan-con-la-tarjeta-del-ad/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Se incorpora esta planilla de entrega de la Tarjeta del Adulto Mayor porque tiene importancia en cuanto a la atención a las personas adultas mayores
- Nota 2: Desde la gestión 2024, la Unidad del Adulto Mayor se descentraliza de la Unidad de Personas con Discapacidad, como unidad independiente

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c118-cantidad-de-personas-adultas-mayores-que-cuentan-con-la-tarjeta-del-ad/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=118&o=c`, API `GET cuadro/118`).
