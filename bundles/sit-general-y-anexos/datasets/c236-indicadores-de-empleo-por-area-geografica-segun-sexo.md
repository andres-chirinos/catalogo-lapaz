---
type: Dataset
title: INDICADORES DE EMPLEO POR ÁREA GEOGRÁFICA SEGÚN SEXO
description: 'MUNICIPIO DE LA PAZ: INDICADORES DE EMPLEO POR ÁREA GEOGRÁFICA SEGÚN SEXO, 2012 Y 2018 ((En
  porcentaje)). Fuente: Secretaría Municipal de Planificación - Dirección de Investigación, Información
  y Estadísticas Municipales - Encuesta de Empleo 2012. Encuesta Municipal de Hogares 2018 y 2023.'
resource: /nodes/c236-indicadores-de-empleo-por-area-geografica-segun-sexo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-2
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c236-indicadores-de-empleo-por-area-geografica-segun-sexo/datapackage.yaml
  title: Contrato Frictionless Data Package de INDICADORES DE EMPLEO POR ÁREA GEOGRÁFICA SEGÚN SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=236&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=236
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c236-indicadores-de-empleo-por-area-geografica-segun-sexo/datapackage.yaml
    sha256: ac308ed494d149e79588a3ece22df126b2d926fa6c96ce18eff7037d16b4a4ee
  distributions:
  - path: /nodes/c236-indicadores-de-empleo-por-area-geografica-segun-sexo/data.csv
    sha256: 860e171dc886f40647401431a76e65d1c025e4a11793c099d419efc6939c2dcf
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2012-01-01'
      end: '2023-12-31'
---

# INDICADORES DE EMPLEO POR ÁREA GEOGRÁFICA SEGÚN SEXO

MUNICIPIO DE LA PAZ: INDICADORES DE EMPLEO POR ÁREA GEOGRÁFICA SEGÚN SEXO, 2012 Y 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `236` (Capítulo 2: Información General)
- **Fuente institucional:** Secretaría Municipal de Planificación - Dirección de Investigación, Información y Estadísticas Municipales - Encuesta de Empleo 2012. Encuesta Municipal de Hogares 2018 y 2023
- **Unidad de medida:** (En porcentaje)
- **Última actualización SIT:** `2026-11-12T20:02:21.292Z`
- **Registros extraídos:** 108 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c236-indicadores-de-empleo-por-area-geografica-segun-sexo/datapackage.yaml) y [`data.csv`](../nodes/c236-indicadores-de-empleo-por-area-geografica-segun-sexo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Definición de Indicadores:
- Índice de Carga Económica se calcula como: ICE=(PEI/PEA)*100
- Tasa de Oferta Potencial se calcula como: TOP=(PET/PT)*100
- Tasa Bruta de Participación se calcula como: TBP=(PEA/PT)*100
- Tasa de Cesantía se calcula como: TC=(DC/PEA)*100
- Tasa de Desempleo Abierto se calcula como: TDA=(PDA/PEA)*100
- Tasa Global de Participación se calcula como: TGP=(PEA/PET)*100
- Donde:
- PT: Población Total
- PET: Población en Edad de Trabajar
- PEA: Población Económicamente Activa
- PEI: Población Económicamente Inactiva
- PDA: Población Desempleada Abierta
- DC: Desempleada Cesante

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c236-indicadores-de-empleo-por-area-geografica-segun-sexo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=236&o=c`, API `GET cuadro/236`).
