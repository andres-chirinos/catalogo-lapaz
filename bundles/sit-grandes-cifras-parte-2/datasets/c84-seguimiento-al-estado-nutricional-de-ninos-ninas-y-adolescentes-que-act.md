---
type: Dataset
title: SEGUIMIENTO AL ESTADO NUTRICIONAL DE NIÑOS, NIÑAS Y ADOLESCENTES QUE ACTUALMENTE TIENEN SU CARNET
  DE SALUD
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SEGUIMIENTO AL ESTADO NUTRICIONAL DE NIÑOS, NIÑAS
  Y ADOLESCENTES QUE ACTUALMENTE TIENEN SU CARNET DE SALUD (1), 2010 - 2021 (p) ((En porcentaje)). Fuente:
  Secretaría Municipal de Desarrollo Humano - Dirección de Educación.'
resource: /nodes/c84-seguimiento-al-estado-nutricional-de-ninos-ninas-y-adolescentes-que-act/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c84-seguimiento-al-estado-nutricional-de-ninos-ninas-y-adolescentes-que-act/datapackage.yaml
  title: Contrato Frictionless Data Package de SEGUIMIENTO AL ESTADO NUTRICIONAL DE NIÑOS, NIÑAS Y ADOLESCENTES
    QUE ACTUALMENTE TIENEN SU CARNET DE SALUD
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=84&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=84
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c84-seguimiento-al-estado-nutricional-de-ninos-ninas-y-adolescentes-que-act/datapackage.yaml
    sha256: 249e0dfca97018420ee3b9486441d8c89732db22e7dfc6118d552c007b0da00a
  distributions:
  - path: /nodes/c84-seguimiento-al-estado-nutricional-de-ninos-ninas-y-adolescentes-que-act/data.csv
    sha256: 1dab4e571fe5b7ed377ba24b754ca81846a93a2d0c05bce48f9fcb28c559a8ea
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# SEGUIMIENTO AL ESTADO NUTRICIONAL DE NIÑOS, NIÑAS Y ADOLESCENTES QUE ACTUALMENTE TIENEN SU CARNET DE SALUD

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: SEGUIMIENTO AL ESTADO NUTRICIONAL DE NIÑOS, NIÑAS Y ADOLESCENTES QUE ACTUALMENTE TIENEN SU CARNET DE SALUD (1), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `84` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Educación
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-10T19:52:54.041Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c84-seguimiento-al-estado-nutricional-de-ninos-ninas-y-adolescentes-que-act/datapackage.yaml) y [`data.csv`](../nodes/c84-seguimiento-al-estado-nutricional-de-ninos-ninas-y-adolescentes-que-act/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En la gestión 2020 el estudio no culminó por pandemia COVID-19
- (2) La gestión 2021, no se realizo el estudió por la pandemia COVID-19, las clases en la unidades educativas eran virtuales. Asimismo, se aclara que hasta el 31 de diciembre de 2021, la Dirección de Educación dependía de la Secretaría Municipal de Educación y Cultura Ciudadana
- (3) Los datos que reflejan el 2022 son estudios epidemiológicos de las prevalencias de malnutrición en el Municipio de La Paz en base a los datos UNACE - Carrera de Nutrición y Dietética UMSA
- (4) En la gestión 2023 se depuraron y sistematizaron los datos de los estudios de Vigilancia Epidemiológica Nutricional del Escolar realizados en la gestión 2022 y se publicaron los resultados en el mes de julio del 2023, información obtenida de la UNACE - UMSA - Carrera de Nutrición y Dietética

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c84-seguimiento-al-estado-nutricional-de-ninos-ninas-y-adolescentes-que-act/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=84&o=c`, API `GET cuadro/84`).
