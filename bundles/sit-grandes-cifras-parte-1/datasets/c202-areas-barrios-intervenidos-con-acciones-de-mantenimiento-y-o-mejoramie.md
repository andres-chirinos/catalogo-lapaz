---
type: Dataset
title: ÁREAS/BARRIOS INTERVENIDOS CON ACCIONES DE MANTENIMIENTO Y/O MEJORAMIENTO, SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ÁREAS INTERVENIDAS A TRAVÉS DEL PLAN INTEGRAL DE
  BARRIOS SEGÚN MACRODISTRITO, 2010 - 2021 (p) ((En número de áreas intervenidas)). Fuente: Secretaría
  Municipal de Infraestructura Pública - Dirección de Mantenimiento.'
resource: /nodes/c202-areas-barrios-intervenidos-con-acciones-de-mantenimiento-y-o-mejoramie/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c202-areas-barrios-intervenidos-con-acciones-de-mantenimiento-y-o-mejoramie/datapackage.yaml
  title: Contrato Frictionless Data Package de ÁREAS/BARRIOS INTERVENIDOS CON ACCIONES DE MANTENIMIENTO
    Y/O MEJORAMIENTO, SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=202&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=202
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c202-areas-barrios-intervenidos-con-acciones-de-mantenimiento-y-o-mejoramie/datapackage.yaml
    sha256: 25e22fc8d810c46690a976abca6119338fec4f26cc1ba64cfb37fb9bef1e1bef
  distributions:
  - path: /nodes/c202-areas-barrios-intervenidos-con-acciones-de-mantenimiento-y-o-mejoramie/data.csv
    sha256: f2e7d109cc2f3dfaac331c542aac74b8189b5f9458f60389b7cfe05e9db5e1f1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ÁREAS/BARRIOS INTERVENIDOS CON ACCIONES DE MANTENIMIENTO Y/O MEJORAMIENTO, SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ÁREAS INTERVENIDAS A TRAVÉS DEL PLAN INTEGRAL DE BARRIOS SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `202` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Mantenimiento
- **Unidad de medida:** (En número de áreas intervenidas)
- **Última actualización SIT:** `2026-10-29T20:00:47.604Z`
- **Registros extraídos:** 144 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c202-areas-barrios-intervenidos-con-acciones-de-mantenimiento-y-o-mejoramie/datapackage.yaml) y [`data.csv`](../nodes/c202-areas-barrios-intervenidos-con-acciones-de-mantenimiento-y-o-mejoramie/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota1 : La intervención a través del mejoramiento integral de los barrios puede tardar más de una gestión. En pasadas gestiones se desarrollaban acciones de mejoramiento integral mediante ejecución por administración directa, si estas acciones iniciaban en fechas cercanas al último bimestre, muy posiblemente continuaban hasta la siguiente gestión (cambio de año), produciéndose similar escenario si la intervención es de mayor magnitud
- Nota 2: Durante la gestión 2020 no se realizaron intervenciones en el marco del plan integral de barrios debido a la pandemia por COVID-19
- Nota 3: A partir de la gestión 2024 este ámbito de intervenciones fueron trasladadas a la Unidad de Mantenimiento e Infraestructura Vial de la Dirección de Mantenimiento de la Secretaría Municipal de Infraestructura Pública, dejando de estar bajo el control del Despacho de la Secretaría y enmarcándose dentro del segmento de acciones viales
- Nota 5: Durante la gestión 2025 se desarrollaron acciones de mantenimiento e infraestructura en el ámbito vial, por lo que, al ser más puntales las labores a desarrollar, se puede tener un mayor número de acciones

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c202-areas-barrios-intervenidos-con-acciones-de-mantenimiento-y-o-mejoramie/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=202&o=c`, API `GET cuadro/202`).
