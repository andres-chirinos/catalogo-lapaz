---
type: Dataset
title: PERSONAS MAYORES DE 18 AÑOS QUE SE SIENTEN SEGUROS CAMINANDO SOLO(A) POR SU VECINDARIO DE NOCHE
  POR MACRODISTRITO
description: 'MUNICIPIO DE LA PAZ: PERSONAS MAYORES DE 18 AÑOS QUE SE SIENTEN SEGUROS CAMINANDO SOLO(A)
  POR SU VECINDARIO DE NOCHE POR MACRODISTRITO, 2018 ((En porcentaje)). Fuente: Secretaría Municipal de
  Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal
  de Hogares 2018 y 2023.'
resource: /nodes/c289-personas-mayores-de-18-anos-que-se-sienten-seguros-caminando-solo-a-po/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c289-personas-mayores-de-18-anos-que-se-sienten-seguros-caminando-solo-a-po/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS MAYORES DE 18 AÑOS QUE SE SIENTEN SEGUROS CAMINANDO
    SOLO(A) POR SU VECINDARIO DE NOCHE POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=289&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=289
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c289-personas-mayores-de-18-anos-que-se-sienten-seguros-caminando-solo-a-po/datapackage.yaml
    sha256: d2ab2fdca281e6b2c21162da00b83f847a1fe4f2903a13d61531204055e52729
  distributions:
  - path: /nodes/c289-personas-mayores-de-18-anos-que-se-sienten-seguros-caminando-solo-a-po/data.csv
    sha256: c5e892dcfbef47cdd6217417a709b8776756f38966fbcfa046abfd5be3e00c44
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2023-12-31'
---

# PERSONAS MAYORES DE 18 AÑOS QUE SE SIENTEN SEGUROS CAMINANDO SOLO(A) POR SU VECINDARIO DE NOCHE POR MACRODISTRITO

MUNICIPIO DE LA PAZ: PERSONAS MAYORES DE 18 AÑOS QUE SE SIENTEN SEGUROS CAMINANDO SOLO(A) POR SU VECINDARIO DE NOCHE POR MACRODISTRITO, 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `289` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-11T23:54:01.643Z`
- **Registros extraídos:** 100 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c289-personas-mayores-de-18-anos-que-se-sienten-seguros-caminando-solo-a-po/datapackage.yaml) y [`data.csv`](../nodes/c289-personas-mayores-de-18-anos-que-se-sienten-seguros-caminando-solo-a-po/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c289-personas-mayores-de-18-anos-que-se-sienten-seguros-caminando-solo-a-po/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=289&o=c`, API `GET cuadro/289`).
