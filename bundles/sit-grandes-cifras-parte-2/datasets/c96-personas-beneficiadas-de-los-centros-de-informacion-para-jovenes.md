---
type: Dataset
title: PERSONAS BENEFICIADAS DE LOS CENTROS DE INFORMACIÓN PARA JÓVENES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS BENEFICIADAS DE LOS CENTROS DE INFORMACIÓN
  PARA JÓVENES, 2010 - 2021 (p) ((En número)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección
  de Atención Social Integral –Instituto de la Juventud.'
resource: /nodes/c96-personas-beneficiadas-de-los-centros-de-informacion-para-jovenes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c96-personas-beneficiadas-de-los-centros-de-informacion-para-jovenes/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS BENEFICIADAS DE LOS CENTROS DE INFORMACIÓN PARA
    JÓVENES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=96&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=96
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c96-personas-beneficiadas-de-los-centros-de-informacion-para-jovenes/datapackage.yaml
    sha256: 901d938e8df4793f6cfa70b15ba5066c1ee65b6c1663e39386065c0b905fc50a
  distributions:
  - path: /nodes/c96-personas-beneficiadas-de-los-centros-de-informacion-para-jovenes/data.csv
    sha256: 6cb79c7f1314ea64474616c1bfbccb8e4bd64f1453270c9ec0e8833e31452084
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PERSONAS BENEFICIADAS DE LOS CENTROS DE INFORMACIÓN PARA JÓVENES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAS BENEFICIADAS DE LOS CENTROS DE INFORMACIÓN PARA JÓVENES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `96` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral –Instituto de la Juventud
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T15:33:33.187Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c96-personas-beneficiadas-de-los-centros-de-informacion-para-jovenes/datapackage.yaml) y [`data.csv`](../nodes/c96-personas-beneficiadas-de-los-centros-de-informacion-para-jovenes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir de 2010, se realiza un cambio de enfoque, enmarcado en el plan de desarrollo del GAMLP
- Nota 2: En la gestión 2020, a partir de abril los CIJ funcionan de manera virtual y los beneficiarios no se cuentan con criterio territorial
- Nota 3: En la gestión 2021, los CIJ impartieron clases semipresenciales y virtuales
- Nota 4: En la gestión 2022 se llevaron a cabo tallares de capacitación en los centros ubicados en los macrodistritos de Periférica, San Antonio y Cotahuma
- Nota 5: En la gestión 2023 solo se tuvo en funcionamiento dos Centros de Información para Jóvenes en San Antonio y Cotahuma, desde el mes de enero a agosto
- Nota 6: Durante la gestión 2025, los Centros de Información para Jóvenes también implementaron espacios de atención en modalidad virtual, alcanzando un total de 11.338 beneficiarios a través de reuniones virtuales. Cabe aclarar que estos datos no corresponden a ningún macro distrito específico, por lo que, para fines de control y sistematización de la información, se recomienda su registro en una fila independiente.nible
- n.d.: No disponible

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c96-personas-beneficiadas-de-los-centros-de-informacion-para-jovenes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=96&o=c`, API `GET cuadro/96`).
