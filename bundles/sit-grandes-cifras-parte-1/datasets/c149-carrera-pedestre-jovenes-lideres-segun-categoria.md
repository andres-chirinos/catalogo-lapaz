---
type: Dataset
title: CARRERA PEDESTRE JÓVENES LÍDERES SEGÚN CATEGORÍA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CARRERA PEDESTRE JÓVENES LÍDERES SEGÚN CATEGORÍA,
  2010 - 2021 (p) ((En número de participantes)). Fuente: Secretaría Municipal de Desarrollo Humano -
  Dirección de Salud y Deportes.'
resource: /nodes/c149-carrera-pedestre-jovenes-lideres-segun-categoria/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c149-carrera-pedestre-jovenes-lideres-segun-categoria/datapackage.yaml
  title: Contrato Frictionless Data Package de CARRERA PEDESTRE JÓVENES LÍDERES SEGÚN CATEGORÍA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=149&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=149
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c149-carrera-pedestre-jovenes-lideres-segun-categoria/datapackage.yaml
    sha256: a378eff0c3f9de58a1dc69a41007fffb380332cdd1b55991d0b8423b7da22d4d
  distributions:
  - path: /nodes/c149-carrera-pedestre-jovenes-lideres-segun-categoria/data.csv
    sha256: da909136aa48598653ba6bfe947029cc1532a4628269bbba277f719182dd1bcd
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CARRERA PEDESTRE JÓVENES LÍDERES SEGÚN CATEGORÍA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CARRERA PEDESTRE JÓVENES LÍDERES SEGÚN CATEGORÍA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `149` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número de participantes)
- **Última actualización SIT:** `2026-05-21T16:38:04.479Z`
- **Registros extraídos:** 96 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c149-carrera-pedestre-jovenes-lideres-segun-categoria/datapackage.yaml) y [`data.csv`](../nodes/c149-carrera-pedestre-jovenes-lideres-segun-categoria/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En las gestiones 2011 al 2015 en la categoría "D" no hubo ningún inscrito
- Nota 2: La carrera cubre una distancia de 6 kilometros
- Nota 3: Debido a la pandemia por COVID-19, la gestión 2021 no se realizaron carreras pedestres
- Nota 4: En la gestión 2022, no se realizó la carrera pedestre, debido al cambio de cronograma.
- Nota: 5: En la gestión 2024 no se realizó la carrera pedestre por que la Asociación con la que se trabajaba, los realizo con la Gobernación
- (1) La categoría "D" (sin número) implica a los atletas que no alcanzaron a la inscripción, pero participaron de la carrera, razón por la cuál se los incluye en el cuadro
- (2) En la gestión 2014 se implementa la Categoría Libre Cat "E" (sin restricciones de edad)
- (3) En la gestión 2015 se implementa la Categoría Especial Libre (padres e hijos hasta 12 años)
- n.a.: No aplica
- n.r.: no se realizo (por pandemia sanitaria COVID-19, 2020, 2021)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c149-carrera-pedestre-jovenes-lideres-segun-categoria/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=149&o=c`, API `GET cuadro/149`).
