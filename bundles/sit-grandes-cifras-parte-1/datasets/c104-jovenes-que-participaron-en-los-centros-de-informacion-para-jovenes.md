---
type: Dataset
title: JÓVENES QUE PARTICIPARON EN LOS CENTROS DE INFORMACIÓN PARA JÓVENES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: JÓVENES QUE PARTICIPARON EN LOS CENTROS DE INFORMACIÓN
  PARA JÓVENES, 2010 - 2021 (p) ((En número)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección
  de Atención Social Integral –Instituto de la Juventud.'
resource: /nodes/c104-jovenes-que-participaron-en-los-centros-de-informacion-para-jovenes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c104-jovenes-que-participaron-en-los-centros-de-informacion-para-jovenes/datapackage.yaml
  title: Contrato Frictionless Data Package de JÓVENES QUE PARTICIPARON EN LOS CENTROS DE INFORMACIÓN
    PARA JÓVENES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=104&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=104
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c104-jovenes-que-participaron-en-los-centros-de-informacion-para-jovenes/datapackage.yaml
    sha256: 588d164113c8d8342a4a0174bf2214f4299b587db7aee95d5f69a15dc2baf67d
  distributions:
  - path: /nodes/c104-jovenes-que-participaron-en-los-centros-de-informacion-para-jovenes/data.csv
    sha256: 228346a18d8baa50e83f9f270a29c99df4633915bdcff8f389f0cb69ff173373
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2021-12-31'
---

# JÓVENES QUE PARTICIPARON EN LOS CENTROS DE INFORMACIÓN PARA JÓVENES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: JÓVENES QUE PARTICIPARON EN LOS CENTROS DE INFORMACIÓN PARA JÓVENES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `104` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral –Instituto de la Juventud
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-13T14:21:14.918Z`
- **Registros extraídos:** 79 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c104-jovenes-que-participaron-en-los-centros-de-informacion-para-jovenes/datapackage.yaml) y [`data.csv`](../nodes/c104-jovenes-que-participaron-en-los-centros-de-informacion-para-jovenes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Información correspondiente a los meses de Junio a Diciembre de 2010
- (2) Las actividades realizadas en las Centros de Información para Jóvenes correspondieron a clases de danza, teatro, fotografía, capoeira, defensa personal, talleres en derechos sexuales y reproductivos, participación ciudadana y prevención de la violencia basada en género
- (3) Para la gestión 2014 no se ha realizado la atención del Centro de Información para Jóvenes en el Macrodistrito Centro, teniéndose planificado su reconstrucción durante la gestión 2016
- (4) En la gestión 2020, los Centros de Información de Jóvenes (CIJ) impartieron clases virtuales que fue de alcance masivo
- (5) En la gestión 2021, los Centros de Información de Jóvenes la atención fue semipresencial y también se impartieron clases virtuales
- (6) En la gestión 2022 se pudo hacer el uso normal de los Centros de Información de Jóvenes con un total de beneficiarios de 3134
- (7) En la gestión 2023 desde el mes de enero a agosto funcionaron 2 Centros de Información de Jóvenes obteniendo un total de beneficiarios de 656
- (8) Durante la gestión 2025, se registró un incremento en los Centros de Información para Jóvenes, como resultado de la consolidación del trabajo de los Gabinetes de Atención Integral para Estudiantes (GAIE), lo que permitió ampliar el acceso a unidades educativas y alcanzar a un mayor número de beneficiarios.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c104-jovenes-que-participaron-en-los-centros-de-informacion-para-jovenes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=104&o=c`, API `GET cuadro/104`).
