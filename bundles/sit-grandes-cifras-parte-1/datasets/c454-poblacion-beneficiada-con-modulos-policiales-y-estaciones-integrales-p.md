---
type: Dataset
title: POBLACIÓN BENEFICIADA CON MÓDULOS POLICIALES Y ESTACIONES INTEGRALES POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: POBLACIÓN BENEFICIADA CON MÓDULOS POLICIALES Y ESTACIONES
  INTEGRALES POR MACRODISTRITO, 2021 (p) ((En número de personas)). Fuente: Secretaría Municipal de Movilidad
  y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional.'
resource: /nodes/c454-poblacion-beneficiada-con-modulos-policiales-y-estaciones-integrales-p/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c454-poblacion-beneficiada-con-modulos-policiales-y-estaciones-integrales-p/datapackage.yaml
  title: Contrato Frictionless Data Package de POBLACIÓN BENEFICIADA CON MÓDULOS POLICIALES Y ESTACIONES
    INTEGRALES POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=454&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=454
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c454-poblacion-beneficiada-con-modulos-policiales-y-estaciones-integrales-p/datapackage.yaml
    sha256: b6313d824fd9229518789fc8440c44cca9f6ea8eb31014ebf4c7ba5e04b2b92a
  distributions:
  - path: /nodes/c454-poblacion-beneficiada-con-modulos-policiales-y-estaciones-integrales-p/data.csv
    sha256: 995348318fdfe183bd6ed15d816e3184c60f3c30424c042f3c434c133d17bf57
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# POBLACIÓN BENEFICIADA CON MÓDULOS POLICIALES Y ESTACIONES INTEGRALES POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: POBLACIÓN BENEFICIADA CON MÓDULOS POLICIALES Y ESTACIONES INTEGRALES POR MACRODISTRITO, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `454` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-04-22T18:17:10.487Z`
- **Registros extraídos:** 40 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c454-poblacion-beneficiada-con-modulos-policiales-y-estaciones-integrales-p/datapackage.yaml) y [`data.csv`](../nodes/c454-poblacion-beneficiada-con-modulos-policiales-y-estaciones-integrales-p/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Se considera la cantidad de la población por macrodistrito tomando en cuenta la proyección de la Secretaría Municipal de Planificación para 2024, con base al crecimiento intercensal 1992-2001 del Instituto Nacional de Estadística para el Municipio de La Paz (tasa de crecimiento 1,11%)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c454-poblacion-beneficiada-con-modulos-policiales-y-estaciones-integrales-p/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=454&o=c`, API `GET cuadro/454`).
