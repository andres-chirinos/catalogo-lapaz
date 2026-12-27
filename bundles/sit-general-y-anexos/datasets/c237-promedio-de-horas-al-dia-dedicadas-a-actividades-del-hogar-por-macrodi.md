---
type: Dataset
title: PROMEDIO DE HORAS AL DÍA DEDICADAS A ACTIVIDADES DEL HOGAR POR MACRODISTRITO Y GRUPOS DE EDAD SEGÚN
  SEXO
description: 'MUNICIPIO DE LA PAZ: PROMEDIO DE HORAS AL DÍA DEDICADAS A ACTIVIDADES DEL HOGAR POR MACRODISTRITO
  Y GRUPOS DE EDAD SEGÚN SEXO, 2018 ((En horas)). Fuente: Secretaría Municipal de Planificación - Dirección
  de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c237-promedio-de-horas-al-dia-dedicadas-a-actividades-del-hogar-por-macrodi/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c237-promedio-de-horas-al-dia-dedicadas-a-actividades-del-hogar-por-macrodi/datapackage.yaml
  title: Contrato Frictionless Data Package de PROMEDIO DE HORAS AL DÍA DEDICADAS A ACTIVIDADES DEL HOGAR
    POR MACRODISTRITO Y GRUPOS DE EDAD SEGÚN SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=237&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=237
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c237-promedio-de-horas-al-dia-dedicadas-a-actividades-del-hogar-por-macrodi/datapackage.yaml
    sha256: 4964d7de5e085c2628a11414fd05f8324385ca8a25fd45594cef4b61a93a4b4b
  distributions:
  - path: /nodes/c237-promedio-de-horas-al-dia-dedicadas-a-actividades-del-hogar-por-macrodi/data.csv
    sha256: 6476d9bcdc779ef9f81fce4e5cd3bfb8880885bfa493aabc3ad761d28dfe9e6b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2018-01-01'
      end: '2023-12-31'
---

# PROMEDIO DE HORAS AL DÍA DEDICADAS A ACTIVIDADES DEL HOGAR POR MACRODISTRITO Y GRUPOS DE EDAD SEGÚN SEXO

MUNICIPIO DE LA PAZ: PROMEDIO DE HORAS AL DÍA DEDICADAS A ACTIVIDADES DEL HOGAR POR MACRODISTRITO Y GRUPOS DE EDAD SEGÚN SEXO, 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `237` (Capítulo 2: Información General)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En horas)
- **Última actualización SIT:** `2026-11-12T20:02:12.696Z`
- **Registros extraídos:** 360 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c237-promedio-de-horas-al-dia-dedicadas-a-actividades-del-hogar-por-macrodi/datapackage.yaml) y [`data.csv`](../nodes/c237-promedio-de-horas-al-dia-dedicadas-a-actividades-del-hogar-por-macrodi/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c237-promedio-de-horas-al-dia-dedicadas-a-actividades-del-hogar-por-macrodi/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=237&o=c`, API `GET cuadro/237`).
