---
type: Dataset
title: NIÑAS Y NIÑOS ATENDIDOS EN CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL SEGÚN SEXO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NIÑAS (1) Y NIÑOS ATENDIDOS EN CENTROS MUNICIPALES
  PARA EL DESARROLLO INFANTIL(2) SEGÚN SEXO, 2010 - 2021 (p) ((En número)). Fuente: Secretaria Municipal
  de Desarrollo Humano -Dirección de Atención Social Integral.'
resource: /nodes/c108-ninas-y-ninos-atendidos-en-centros-municipales-para-el-desarrollo-infa/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c108-ninas-y-ninos-atendidos-en-centros-municipales-para-el-desarrollo-infa/datapackage.yaml
  title: Contrato Frictionless Data Package de NIÑAS Y NIÑOS ATENDIDOS EN CENTROS MUNICIPALES PARA EL
    DESARROLLO INFANTIL SEGÚN SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=108&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=108
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c108-ninas-y-ninos-atendidos-en-centros-municipales-para-el-desarrollo-infa/datapackage.yaml
    sha256: 7b22a8decca5c9577483496f68a549e52ef98014223edce1b1906892e91e57ab
  distributions:
  - path: /nodes/c108-ninas-y-ninos-atendidos-en-centros-municipales-para-el-desarrollo-infa/data.csv
    sha256: a728413a61a7b7bc1e85f27263eb2b217febab9aa24aaa5af367ccaa2aa7dd14
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# NIÑAS Y NIÑOS ATENDIDOS EN CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL SEGÚN SEXO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: NIÑAS (1) Y NIÑOS ATENDIDOS EN CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL(2) SEGÚN SEXO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `108` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T15:22:48.023Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c108-ninas-y-ninos-atendidos-en-centros-municipales-para-el-desarrollo-infa/datapackage.yaml) y [`data.csv`](../nodes/c108-ninas-y-ninos-atendidos-en-centros-municipales-para-el-desarrollo-infa/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Incluye información de Centros Infantiles Municipales más Centros Infantiles dependientes del Gobierno Autónomo Departamental de La Paz
- (1) A partir de la gestión 2011, ya no existen Centros Infantiles del Gobierno Autónomo Departamental de La Paz. Los datos reflejados son de niñas y niños de los Centros dependientes del GAMLP y de los Centros con los que se tiene Convenio Interinstitucional
- (2) A partir de la gestión 2017 el nombre de los Centros se cambia a Centros Municipales para el Desarrollo Infantil
- (3) En 2020, debido a la declaración de emergencia sanitaria por el Brote del COVID-19, el servicio de atención de los Centros Municipales para el Desarrollo Infantil, brindó atención durante dos semanas. Además del total de los CMDI 12 corresponden a CMDI en Convenio con otras Instituciones
- (4) Para 2021, en respuesta a la población se realizó la apertura de los servicios integrales de emergencias a la primera infancia en La Paz de mil colores ¡Por el bien común!
- (5) Se modificaron datos de la gestión 2022 en base a la cantidad de beneficiarios que se realizó en el sistema SIERRA, en el que fue de 2.939 a 2.938

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c108-ninas-y-ninos-atendidos-en-centros-municipales-para-el-desarrollo-infa/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=108&o=c`, API `GET cuadro/108`).
