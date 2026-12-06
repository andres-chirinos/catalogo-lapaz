---
type: Dataset
title: CANTIDAD DE UNIDADES EDUCATIVAS, ESTUDIANTES, PADRES Y MAESTROS PARTICIPANTES DEL PROGRAMA DE FORMACIÓN
  DE JÓVENES LÍDERES EN SEGURIDAD CIUDADANA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE UNIDADES EDUCATIVAS, ESTUDIANTES, PADRES
  Y MAESTROS PARTICIPANTES DEL PROGRAMA DE FORMACIÓN DE JÓVENES LÍDERES EN SEGURIDAD CIUDADANA, 2011 -
  2021 (p) ((En cantidad de participantes)). Fuente: Secretaría Municipal de Movilidad y Seguridad Ciudadana
  - Dirección de Seguridad Ciudadana - Unidad de Prevención y Protección Social.'
resource: /nodes/c464-cantidad-de-unidades-educativas-estudiantes-padres-y-maestros-particip/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c464-cantidad-de-unidades-educativas-estudiantes-padres-y-maestros-particip/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE UNIDADES EDUCATIVAS, ESTUDIANTES, PADRES Y
    MAESTROS PARTICIPANTES DEL PROGRAMA DE FORMACIÓN DE JÓVENES LÍDERES EN SEGURIDAD CIUDADANA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=464&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=464
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c464-cantidad-de-unidades-educativas-estudiantes-padres-y-maestros-particip/datapackage.yaml
    sha256: 8698203dcc64f74e3e259cd3521530bf8ec7f3b2c8f244a76eea46ce3af12eab
  distributions:
  - path: /nodes/c464-cantidad-de-unidades-educativas-estudiantes-padres-y-maestros-particip/data.csv
    sha256: 03fd01f0f322a5301d6e4f99073eda4749caea9b9019a57cfe8e6c0130bb775a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE UNIDADES EDUCATIVAS, ESTUDIANTES, PADRES Y MAESTROS PARTICIPANTES DEL PROGRAMA DE FORMACIÓN DE JÓVENES LÍDERES EN SEGURIDAD CIUDADANA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE UNIDADES EDUCATIVAS, ESTUDIANTES, PADRES Y MAESTROS PARTICIPANTES DEL PROGRAMA DE FORMACIÓN DE JÓVENES LÍDERES EN SEGURIDAD CIUDADANA, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `464` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención y Protección Social
- **Unidad de medida:** (En cantidad de participantes)
- **Última actualización SIT:** `2026-04-29T18:47:04.588Z`
- **Registros extraídos:** 60 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c464-cantidad-de-unidades-educativas-estudiantes-padres-y-maestros-particip/datapackage.yaml) y [`data.csv`](../nodes/c464-cantidad-de-unidades-educativas-estudiantes-padres-y-maestros-particip/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c464-cantidad-de-unidades-educativas-estudiantes-padres-y-maestros-particip/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=464&o=c`, API `GET cuadro/464`).
