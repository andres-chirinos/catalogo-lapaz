---
type: Dataset
title: ATENCIÓN DE LOS NIÑOS Y NIÑAS EN LOS CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NIÑAS Y NIÑOS ATENDIDOS EN LOS CENTROS MUNICIPALES
  PARA EL DESARROLLO INFANTIL(1), 2010 - 2021 (p) ((En número)). Fuente: Secretaria Municipal de Desarrollo
  Humano -Dirección de Atención Social Integral.'
resource: /nodes/c113-atencion-de-los-ninos-y-ninas-en-los-centros-municipales-para-el-desar/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c113-atencion-de-los-ninos-y-ninas-en-los-centros-municipales-para-el-desar/datapackage.yaml
  title: Contrato Frictionless Data Package de ATENCIÓN DE LOS NIÑOS Y NIÑAS EN LOS CENTROS MUNICIPALES
    PARA EL DESARROLLO INFANTIL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=113&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=113
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c113-atencion-de-los-ninos-y-ninas-en-los-centros-municipales-para-el-desar/datapackage.yaml
    sha256: 70bdd5730090f90a393952a446cdc3ead02038cd7e0834c99bb12ec46f2f504b
  distributions:
  - path: /nodes/c113-atencion-de-los-ninos-y-ninas-en-los-centros-municipales-para-el-desar/data.csv
    sha256: e6ad295c03c7b7486c420db7185a7169052ba2968edeb7a2fac0396425aae91b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ATENCIÓN DE LOS NIÑOS Y NIÑAS EN LOS CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NIÑAS Y NIÑOS ATENDIDOS EN LOS CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL(1), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `113` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-13T15:57:13.205Z`
- **Registros extraídos:** 224 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c113-atencion-de-los-ninos-y-ninas-en-los-centros-municipales-para-el-desar/datapackage.yaml) y [`data.csv`](../nodes/c113-atencion-de-los-ninos-y-ninas-en-los-centros-municipales-para-el-desar/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir de la gestión 2012 los Centros Infantiles pasaron a ser de tuición del GAMLP con 69 Centros Infantiles en funcionamiento algunos de ellos de convenio con instituciones como Fundación La Paz, Iglesias, Aldeas Infantiles SOS, etc. en la gestión 2013 se incorporaron 2 Centros Infantiles debido a la demanda de la población
- Nota 2: Solo existen CIM´s en los Macrodistritos Urbanos del Municipio de La Paz
- (1) En 2020, debido a la declaración de emergencia sanitaria por el Brote del COVID-19, el servicio de atención de los Centros Municipales para el Desarrollo Infantil, brindó atención durante dos semanas, además del total de los CMDI 12 corresponden a CMDI en Convenio con otras Instituciones
- CMDI: Centro Municipal para el Desarrollo Infantil es la denominación que tienen actualmente los centros
- CMDI. El incremento en el número de niños atendidos en los Centros Municipales para el Desarrollo Infantil permitió alcanzar la cobertura total, conforme a la capacidad de cada centro.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c113-atencion-de-los-ninos-y-ninas-en-los-centros-municipales-para-el-desar/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=113&o=c`, API `GET cuadro/113`).
