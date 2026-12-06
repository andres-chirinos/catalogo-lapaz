---
type: Dataset
title: INSPECCIONES Y EVALUACIONES TÉCNICAS EN SEGURIDAD Y SALUD OCUPACIONAL A DIFERENTES ÁREAS ORGANIZACIONALES
  DEL GAMLP
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSPECCIONES Y EVALUACIONES TÉCNICAS EN SEGURIDAD
  Y SALUD OCUPACIONAL A DIFERENTES ÁREAS ORGANIZACIONALES DEL GAMLP, 2013 - 2021 (p) ((En número)). Fuente:
  Secretaría Municipal de Administración y Finanzas - Dirección de Gestión de Recursos Humanos.'
resource: /nodes/c73-inspecciones-y-evaluaciones-tecnicas-en-seguridad-y-salud-ocupacional-a/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c73-inspecciones-y-evaluaciones-tecnicas-en-seguridad-y-salud-ocupacional-a/datapackage.yaml
  title: Contrato Frictionless Data Package de INSPECCIONES Y EVALUACIONES TÉCNICAS EN SEGURIDAD Y SALUD
    OCUPACIONAL A DIFERENTES ÁREAS ORGANIZACIONALES DEL GAMLP
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=73&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=73
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c73-inspecciones-y-evaluaciones-tecnicas-en-seguridad-y-salud-ocupacional-a/datapackage.yaml
    sha256: 691911d4f99d46f4297575f492d9efae2fc6b4adeebb14788d60c0964317b5de
  distributions:
  - path: /nodes/c73-inspecciones-y-evaluaciones-tecnicas-en-seguridad-y-salud-ocupacional-a/data.csv
    sha256: 432e8a0e51c32ea5d7d0c2c8db72dee8020692d76001a4e5b1b91f04f0984771
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2013-01-01'
      end: '2025-12-31'
---

# INSPECCIONES Y EVALUACIONES TÉCNICAS EN SEGURIDAD Y SALUD OCUPACIONAL A DIFERENTES ÁREAS ORGANIZACIONALES DEL GAMLP

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INSPECCIONES Y EVALUACIONES TÉCNICAS EN SEGURIDAD Y SALUD OCUPACIONAL A DIFERENTES ÁREAS ORGANIZACIONALES DEL GAMLP, 2013 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `73` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y Finanzas - Dirección de Gestión de Recursos Humanos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-21T23:31:54.578Z`
- **Registros extraídos:** 286 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c73-inspecciones-y-evaluaciones-tecnicas-en-seguridad-y-salud-ocupacional-a/datapackage.yaml) y [`data.csv`](../nodes/c73-inspecciones-y-evaluaciones-tecnicas-en-seguridad-y-salud-ocupacional-a/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Durante la gestión 2020 se realizó las inspecciones y evaluaciones técnicas para la identificación de peligros y riesgos orientados a la prevención de accidentes laborales
- (1) En 2022 denominada como Programa Barrios de Verdad y de Mil Colores, a partir de 2023 es denominada como Agencia por el Bien Común
- (2) En 2022 para optimizar el trabajo de la Secretaría de Movilidad es fusionada a la Secretaría Municipal de Seguridad Ciudadana denominándose Secretaría de Movilidad y Seguridad Ciudadana
- (3) En 2024 la Secretaria Municipal Gestión Integral de Riesgos es denominada como Secretaria Municipal de Resiliencia y Gestión de Vulnerabilidades

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c73-inspecciones-y-evaluaciones-tecnicas-en-seguridad-y-salud-ocupacional-a/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=73&o=c`, API `GET cuadro/73`).
