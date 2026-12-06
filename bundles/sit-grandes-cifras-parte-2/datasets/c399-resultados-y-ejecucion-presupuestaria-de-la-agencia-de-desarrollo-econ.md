---
type: Dataset
title: RESULTADOS Y EJECUCIÓN PRESUPUESTARIA DE LA AGENCIA DE DESARROLLO ECONÓMICO LOCAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ:RESULTADOS Y EJECUCIÓN PRESUPUESTARIA DE LA AGENCIA
  DE DESARROLLO ECONÓMICO LOCAL, 2011 - 2021 (p) ((En bolivianos, número de actividades y porcentaje)).
  Fuente: Secretaría Ejecutiva Municipal- Dirección de Actividades Económicas, Promoción de Inversiones
  y Turismo.'
resource: /nodes/c399-resultados-y-ejecucion-presupuestaria-de-la-agencia-de-desarrollo-econ/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c399-resultados-y-ejecucion-presupuestaria-de-la-agencia-de-desarrollo-econ/datapackage.yaml
  title: Contrato Frictionless Data Package de RESULTADOS Y EJECUCIÓN PRESUPUESTARIA DE LA AGENCIA DE
    DESARROLLO ECONÓMICO LOCAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=399&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=399
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c399-resultados-y-ejecucion-presupuestaria-de-la-agencia-de-desarrollo-econ/datapackage.yaml
    sha256: 99d9c51ddd544fd337a6a5104c53f827358a32cf90460bb58d0202a72e568049
  distributions:
  - path: /nodes/c399-resultados-y-ejecucion-presupuestaria-de-la-agencia-de-desarrollo-econ/data.csv
    sha256: deae8725b9e5c110c147db95c64b7802675ed8c2db1bdb9002ae36002ed57fb7
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# RESULTADOS Y EJECUCIÓN PRESUPUESTARIA DE LA AGENCIA DE DESARROLLO ECONÓMICO LOCAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ:RESULTADOS Y EJECUCIÓN PRESUPUESTARIA DE LA AGENCIA DE DESARROLLO ECONÓMICO LOCAL, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `399` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal- Dirección de Actividades Económicas, Promoción de Inversiones y Turismo
- **Unidad de medida:** (En bolivianos, número de actividades y porcentaje)
- **Última actualización SIT:** `2026-09-07T19:51:03.815Z`
- **Registros extraídos:** 255 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c399-resultados-y-ejecucion-presupuestaria-de-la-agencia-de-desarrollo-econ/datapackage.yaml) y [`data.csv`](../nodes/c399-resultados-y-ejecucion-presupuestaria-de-la-agencia-de-desarrollo-econ/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: ADEL realiza diferentes actividades según requerimiento, sin embargo se tienen actividades recurrentes, como ser capacitaciones, seminarios, eventos de promoción, entre otras . De 2011 a 2015 el funcionamiento de la agencia fue principalmente articulador para la creación de nuevos proyectos dentro de la DCE - SMDE.
- Nota 2: En 2019 se agregó las variables de número de beneficiarios de capacitaciones y ferias según área de trabajo de la ADEL a las gestiones 2017, 2018 y 2019
- Nota 3: Las ferias artesanales ya no son organizadas por la ADEL desde la gestión 2019
- (1) Las ferias agropecuarias son realizadas por la ADEL como coorganizadas con los municipios de la región metropolitana de La Paz, desde la gestión 2022 se suman los mercados móviles que son ferias pequeñas en diferentes zonas del municipio de La Paz
- ADEL: Agencia de Desarrollo Local

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c399-resultados-y-ejecucion-presupuestaria-de-la-agencia-de-desarrollo-econ/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=399&o=c`, API `GET cuadro/399`).
