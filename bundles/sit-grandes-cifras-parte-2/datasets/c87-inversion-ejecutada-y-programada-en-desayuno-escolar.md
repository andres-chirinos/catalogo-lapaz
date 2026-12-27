---
type: Dataset
title: INVERSIÓN EJECUTADA Y PROGRAMADA EN DESAYUNO ESCOLAR
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EJECUTADA Y PROGRAMADA EN DESAYUNO ESCOLAR
  SEGÚN GESTIÓN, 2010 - 2021 (p) ((En bolivianos y dólares americanos)). Fuente: Secretaría Municipal
  de Desarrollo Humano - Dirección de Educación.'
resource: /nodes/c87-inversion-ejecutada-y-programada-en-desayuno-escolar/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c87-inversion-ejecutada-y-programada-en-desayuno-escolar/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN EJECUTADA Y PROGRAMADA EN DESAYUNO ESCOLAR
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=87&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=87
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c87-inversion-ejecutada-y-programada-en-desayuno-escolar/datapackage.yaml
    sha256: aa88023fdab9d3e0ef4affcb3ac6517d0d3f3915772c7d2bfa034f7d4ae087c8
  distributions:
  - path: /nodes/c87-inversion-ejecutada-y-programada-en-desayuno-escolar/data.csv
    sha256: 23d82c8b591c094792483ec1422c117b0d4471d55ce28790ac53030c0b56d049
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN EJECUTADA Y PROGRAMADA EN DESAYUNO ESCOLAR

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN EJECUTADA Y PROGRAMADA EN DESAYUNO ESCOLAR SEGÚN GESTIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `87` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Educación
- **Unidad de medida:** (En bolivianos y dólares americanos)
- **Última actualización SIT:** `2026-10-23T22:06:20.233Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c87-inversion-ejecutada-y-programada-en-desayuno-escolar/datapackage.yaml) y [`data.csv`](../nodes/c87-inversion-ejecutada-y-programada-en-desayuno-escolar/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En la gestión 2020 se entregó la canasta estudiantil debido a la pandemia del COVID-19
- (2) En la gestión 2021 se entregó la canasta estudiantil debido a la pandemia del COVID-19. Asimismo, se aclara que hasta el 31 de diciembre de 2021, la Dirección de Educación dependía de la Secretaría Municipal de Educación y Cultura Ciudadana.
- $us: Dólares americanos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c87-inversion-ejecutada-y-programada-en-desayuno-escolar/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=87&o=c`, API `GET cuadro/87`).
