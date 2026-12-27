---
type: Dataset
title: CENTROS DE SALUD Y HOSPITALES CONSTRUIDOS
description: 'CENTROS DE SALUD Y HOSPITALES CONSTRUIDOS ((En bolivianos)). Fuente: Secretaría Municipal
  de Desarrollo Humano - Dirección de Salud y Deportes.'
resource: /nodes/c161-centros-de-salud-y-hospitales-construidos/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c161-centros-de-salud-y-hospitales-construidos/datapackage.yaml
  title: Contrato Frictionless Data Package de CENTROS DE SALUD Y HOSPITALES CONSTRUIDOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=161&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=161
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c161-centros-de-salud-y-hospitales-construidos/datapackage.yaml
    sha256: 7f49b42926161c3211dbf98f0f5950ca8145f768ea95d27129dba340215d7a86
  distributions:
  - path: /nodes/c161-centros-de-salud-y-hospitales-construidos/data.csv
    sha256: b5b70e76e523d19ec4f923359394325717bb066c0cb65e9fc2e440ce353d498d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
---

# CENTROS DE SALUD Y HOSPITALES CONSTRUIDOS

CENTROS DE SALUD Y HOSPITALES CONSTRUIDOS.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `161` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-09-19T02:14:39.426Z`
- **Registros extraídos:** 99 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c161-centros-de-salud-y-hospitales-construidos/datapackage.yaml) y [`data.csv`](../nodes/c161-centros-de-salud-y-hospitales-construidos/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Para la gestión 2012 la inversión en los tres Hospitales de segundo nivel, corresponde al adelanto del 20% respaldado en el Decreto Supremo 181
- Nota 2: Para la gestión 2021, la Construcción del Hospital San Antonio, procedió a resolver el contrato por incumplimiento por parte de la empresa
- (1) Durante la gestión 2013 aún se encontraban en proceso de construcción los Hospitales de Segundo Nivel (La Paz y Cotahuma), los cuales son proyectos multigestión que fueron concluidos durante la gestión 2016
- CS: Centro de Salud
- "se solicita hasta el dia lunes para poder agregar la inforamcion, el cual esta siendo revisado ya que se cambio personal "

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c161-centros-de-salud-y-hospitales-construidos/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=161&o=c`, API `GET cuadro/161`).
