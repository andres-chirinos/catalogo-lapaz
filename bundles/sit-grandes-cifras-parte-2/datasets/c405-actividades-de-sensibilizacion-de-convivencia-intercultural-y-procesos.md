---
type: Dataset
title: ACTIVIDADES DE SENSIBILIZACIÓN DE CONVIVENCIA INTERCULTURAL Y PROCESOS FORMATIVOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES DE SENSIBILIZACIÓN DE CONVIVENCIA INTERCULTURAL
  Y PROCESOS FORMATIVOS, 2012 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Culturas.'
resource: /nodes/c405-actividades-de-sensibilizacion-de-convivencia-intercultural-y-procesos/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c405-actividades-de-sensibilizacion-de-convivencia-intercultural-y-procesos/datapackage.yaml
  title: Contrato Frictionless Data Package de ACTIVIDADES DE SENSIBILIZACIÓN DE CONVIVENCIA INTERCULTURAL
    Y PROCESOS FORMATIVOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=405&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=405
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c405-actividades-de-sensibilizacion-de-convivencia-intercultural-y-procesos/datapackage.yaml
    sha256: f17ad500a77fbaca5e990c40f8a7316410183ad7392884427e597de015fd35b0
  distributions:
  - path: /nodes/c405-actividades-de-sensibilizacion-de-convivencia-intercultural-y-procesos/data.csv
    sha256: 297dec6e99c95875213052612f503bd9c6590894e7dd66442aa863b972fed359
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2025-12-31'
---

# ACTIVIDADES DE SENSIBILIZACIÓN DE CONVIVENCIA INTERCULTURAL Y PROCESOS FORMATIVOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ACTIVIDADES DE SENSIBILIZACIÓN DE CONVIVENCIA INTERCULTURAL Y PROCESOS FORMATIVOS, 2012 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `405` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-06T19:19:24.818Z`
- **Registros extraídos:** 504 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c405-actividades-de-sensibilizacion-de-convivencia-intercultural-y-procesos/datapackage.yaml) y [`data.csv`](../nodes/c405-actividades-de-sensibilizacion-de-convivencia-intercultural-y-procesos/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) La Delegación Municipal para el Fomento de la Interculturalidad empieza a realizar estas actividades en la gestión 2014
- (2) En la gestión 2020 las actividades: Akhullis/Conversatorios con la ciudadanía; Talleres 'Nutrición y prevención de enfermedades a través de la medicina tradicional';y la Celebración día de la Pachamama se llevaron a cabo de forma virtual
- (3) En la gestión 2021 la actividad de la Celebración día de la Pachamama se llevó a cabo de forma virtual
- (4) Debido al cambio de dependencia de los educadores urbanos no se tiene datos de Talleres en Unidades Educativas, además por las restricciones presupuestarias no se han realizado actividades enmarcadas en “Akhullis/Conversatorios con la ciudadanía”, “Talleres 'Nutrición y prevención de enfermedades a través de la medicina tradicional” y “Mesa de Todos Santos por los Mártires de la Democracia”; de igual manera se ha ajustado la cantidad de participantes de las Ferias Dominicales a solo la cantidad de feriantes participantes.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c405-actividades-de-sensibilizacion-de-convivencia-intercultural-y-procesos/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=405&o=c`, API `GET cuadro/405`).
