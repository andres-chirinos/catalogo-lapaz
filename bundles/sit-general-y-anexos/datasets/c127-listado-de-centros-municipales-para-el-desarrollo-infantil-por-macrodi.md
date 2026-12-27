---
type: Dataset
title: LISTADO DE CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL POR MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE SERVICIOS INTEGRALES DE EMERGENCIA A LA
  PRIMERA INFANCIA EN LA PAZ DE MIL COLORES ¡POR EL BIEN COMUN!, 2021 (p) (Centros municipales). Fuente:
  Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral.'
resource: /nodes/c127-listado-de-centros-municipales-para-el-desarrollo-infantil-por-macrodi/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c127-listado-de-centros-municipales-para-el-desarrollo-infantil-por-macrodi/datapackage.yaml
  title: Contrato Frictionless Data Package de LISTADO DE CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL
    POR MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=127&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=127
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c127-listado-de-centros-municipales-para-el-desarrollo-infantil-por-macrodi/datapackage.yaml
    sha256: c6c45bcb065101358de441364abf8227f45f583fd5352aa43dced18fce484b69
  distributions:
  - path: /nodes/c127-listado-de-centros-municipales-para-el-desarrollo-infantil-por-macrodi/data.csv
    sha256: 1e5cc9ba967e5a6c42a31ef1e09b8a353941389af86dee9891ad06770f3ef6ba
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2021-12-31'
---

# LISTADO DE CENTROS MUNICIPALES PARA EL DESARROLLO INFANTIL POR MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO DE SERVICIOS INTEGRALES DE EMERGENCIA A LA PRIMERA INFANCIA EN LA PAZ DE MIL COLORES ¡POR EL BIEN COMUN!, 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `127` (Capítulo 4: Anexos)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral
- **Unidad de medida:** Centros municipales
- **Última actualización SIT:** `2026-09-10T15:51:14.774Z`
- **Registros extraídos:** 105 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c127-listado-de-centros-municipales-para-el-desarrollo-infantil-por-macrodi/datapackage.yaml) y [`data.csv`](../nodes/c127-listado-de-centros-municipales-para-el-desarrollo-infantil-por-macrodi/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Desde la gestión 2017 los Centros se denominan Centros Municipales para el Desarrollo Infantil
- Nota 2: En la Gestión 2020 según Resolución Ejecutiva N.º 182/2020 se autoriza el cierre definitivo de la gestión 2020 del servicio presencial que brindan los Centros Municipales para el Desarrollo; como medida de prevención contra el contagio y la propagación del Coronavirus COVID - 19 en el Municipio de La Paz.
- Nota 3: Para la Gestión 2021, mediante Resolución Ejecutiva Nº 300/2021 de fecha 28 de julio de 2021 se aprueba el Proyecto denominado: "SERVICIO INTEGRAL DE EMERGENCIA A LA PRIMERA INFANCIA EN LA PAZ DE MIL COLORES ¡POR EL BIEN COMÚN!" como respuesta a la demanda de la población, realizando diferentes acciones: Protocolo de Bioseguridad para la atención, coordinaciones con el área de salud para toma de pruebas, etc.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c127-listado-de-centros-municipales-para-el-desarrollo-infantil-por-macrodi/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=127&o=c`, API `GET cuadro/127`).
