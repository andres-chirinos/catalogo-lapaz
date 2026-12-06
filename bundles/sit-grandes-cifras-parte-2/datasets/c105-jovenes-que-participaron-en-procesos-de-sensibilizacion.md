---
type: Dataset
title: JÓVENES QUE PARTICIPARON EN PROCESOS DE SENSIBILIZACIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: JÓVENES QUE PARTICIPARON EN PROCESOS DE SENSIBILIZACIÓN,
  2010 - 2021 (p) ((En número de participantes)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección
  de Atención Social Integral –Instituto de la Juventud.'
resource: /nodes/c105-jovenes-que-participaron-en-procesos-de-sensibilizacion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c105-jovenes-que-participaron-en-procesos-de-sensibilizacion/datapackage.yaml
  title: Contrato Frictionless Data Package de JÓVENES QUE PARTICIPARON EN PROCESOS DE SENSIBILIZACIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=105&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=105
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c105-jovenes-que-participaron-en-procesos-de-sensibilizacion/datapackage.yaml
    sha256: ed689b20b1d80f4acac56d64d74d1609593393a17965a2582a3d31c06caa959e
  distributions:
  - path: /nodes/c105-jovenes-que-participaron-en-procesos-de-sensibilizacion/data.csv
    sha256: 7ec1f23d60cee72fed07b44eb86f0a80e497694c9d1e1622fb805f306af52342
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# JÓVENES QUE PARTICIPARON EN PROCESOS DE SENSIBILIZACIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: JÓVENES QUE PARTICIPARON EN PROCESOS DE SENSIBILIZACIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `105` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral –Instituto de la Juventud
- **Unidad de medida:** (En número de participantes)
- **Última actualización SIT:** `2026-11-13T14:33:16.852Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c105-jovenes-que-participaron-en-procesos-de-sensibilizacion/datapackage.yaml) y [`data.csv`](../nodes/c105-jovenes-que-participaron-en-procesos-de-sensibilizacion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Durante los años 2021, 2022 y 2023, no se realizaron los registros por macrodistritos; estos se llevaron a cabo únicamente de manera general
- (1) En la gestión 2010, estas actividades se desarrollaron entre los meses de Junio y Diciembre
- (2) Eventos que se realizaron en torno a la Ley Municipal de Juventudes incorporados en la gestión 2013
- (3) En la gestión 2020, debido a la cuarentena por la pandemia de COVID-19 las actividades se realizaron de forma virtual, no se cuenta con datos por territorio
- (4) En la gestión 2021, debido a la cuarentena por la pandemia de COVID-19 las actividades se realizaron de forma virtual, no se cuenta con datos por territorio, por lo que, se tiene un total de 151 participantes en "Educación para la sexualidad" y 50 participantes en "Participación Ciudadana"
- (5) En la gestión 2022 se llevaron varios talleres en prevención de violencia, educación de sexualidad y se promovió a la participación de los jóvenes, de manera virtual y presencial. Asimismo, no se cuenta con datos por territorio, por lo que, se tiene un total de 712 participantes en "Educación para la sexualidad" y 1.050 participantes en "Participación Ciudadana"
- (6) En la gestión 2023 se ejecutaron varias actividades de incidencia en varios Macrodistritos y con distintos aliados estratégicos, por que, se tiene un total de 12.010 participantes en "Educación para la sexualidad" y 1.807 participantes en "Participación Ciudadana"
- n.d.: No hay dato

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c105-jovenes-que-participaron-en-procesos-de-sensibilizacion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=105&o=c`, API `GET cuadro/105`).
