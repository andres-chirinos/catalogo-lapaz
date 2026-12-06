---
type: Dataset
title: CANTIDAD DE ESPACIOS HABILITADOS Y POBLACIÓN BENEFICIADA DENTRO EL PROGRAMA LA PAZ ACTIVA - VÍA
  ACTIVA,
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE ESPACIOS HABILITADOS Y POBLACIÓN BENEFICIADA
  DENTRO EL PROGRAMA LA PAZ ACTIVA - VÍA ACTIVA, 2016 - 2021 (p) ((En número de espacios y personas)).
  Fuente: Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes.'
resource: /nodes/c157-cantidad-de-espacios-habilitados-y-poblacion-beneficiada-dentro-el-pro/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c157-cantidad-de-espacios-habilitados-y-poblacion-beneficiada-dentro-el-pro/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE ESPACIOS HABILITADOS Y POBLACIÓN BENEFICIADA
    DENTRO EL PROGRAMA LA PAZ ACTIVA - VÍA ACTIVA,
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=157&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=157
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c157-cantidad-de-espacios-habilitados-y-poblacion-beneficiada-dentro-el-pro/datapackage.yaml
    sha256: 2a227024592b3f82512306c1ea3a62505e8ee1938899652a293eb28644fdb510
  distributions:
  - path: /nodes/c157-cantidad-de-espacios-habilitados-y-poblacion-beneficiada-dentro-el-pro/data.csv
    sha256: 950811bb979a94290d71919ffae8351d4f50f0a6304f18e1bf3fb3610e9ea2aa
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2016-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE ESPACIOS HABILITADOS Y POBLACIÓN BENEFICIADA DENTRO EL PROGRAMA LA PAZ ACTIVA - VÍA ACTIVA,

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NÚMERO DE ESPACIOS HABILITADOS Y POBLACIÓN BENEFICIADA DENTRO EL PROGRAMA LA PAZ ACTIVA - VÍA ACTIVA, 2016 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `157` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número de espacios y personas)
- **Última actualización SIT:** `2026-05-21T16:52:16.239Z`
- **Registros extraídos:** 108 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c157-cantidad-de-espacios-habilitados-y-poblacion-beneficiada-dentro-el-pro/datapackage.yaml) y [`data.csv`](../nodes/c157-cantidad-de-espacios-habilitados-y-poblacion-beneficiada-dentro-el-pro/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El proyecto se implementó en la gestión 2017 según el Plan de Gobierno 24/7
- Nota 2: En la gestión 2021 y 2022 no se implementó el programa La Paz Activa - Vía Activa
- Nota 3: Dentro de las atribuciones de la Dirección de Deportes está establecer prioridades técnicas para definir sus actividades a realizar durante el año, este programa no fue contemplado dentro de los proyectos prioritarios del 2024.
- (1) En la gestión 2020 se implementa la actividad de forma virtual (por la pandemia sanitaria COVID-2019)
- s.d: Sin dato

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c157-cantidad-de-espacios-habilitados-y-poblacion-beneficiada-dentro-el-pro/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=157&o=c`, API `GET cuadro/157`).
