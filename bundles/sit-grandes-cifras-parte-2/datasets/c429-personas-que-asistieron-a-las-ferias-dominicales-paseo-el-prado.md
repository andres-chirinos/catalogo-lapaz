---
type: Dataset
title: PERSONAS QUE ASISTIERON A LAS FERIAS DOMINICALES, PASEO EL PRADO
description: 'MUNICIPIO DE LA PAZ: PERSONAS QUE ASISTIERON A LAS FERIAS DOMINICALES, PASEO EL PRADO 2010
  - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Culturas - Dirección de Producción de la Diversidad
  Cultural y Patrimonio Inmaterial.'
resource: /nodes/c429-personas-que-asistieron-a-las-ferias-dominicales-paseo-el-prado/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c429-personas-que-asistieron-a-las-ferias-dominicales-paseo-el-prado/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAS QUE ASISTIERON A LAS FERIAS DOMINICALES, PASEO
    EL PRADO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=429&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=429
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c429-personas-que-asistieron-a-las-ferias-dominicales-paseo-el-prado/datapackage.yaml
    sha256: 44f7172d782bc739c3e81eceb45f99a4fae97fcd3607829d536d3bde25432388
  distributions:
  - path: /nodes/c429-personas-que-asistieron-a-las-ferias-dominicales-paseo-el-prado/data.csv
    sha256: b59017d4412dc203ebd409cd72f308aa9068e0f2d81b016c3c829d2574d32d1e
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PERSONAS QUE ASISTIERON A LAS FERIAS DOMINICALES, PASEO EL PRADO

MUNICIPIO DE LA PAZ: PERSONAS QUE ASISTIERON A LAS FERIAS DOMINICALES, PASEO EL PRADO 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `429` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Producción de la Diversidad Cultural y Patrimonio Inmaterial
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T19:29:14.097Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c429-personas-que-asistieron-a-las-ferias-dominicales-paseo-el-prado/datapackage.yaml) y [`data.csv`](../nodes/c429-personas-que-asistieron-a-las-ferias-dominicales-paseo-el-prado/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La Feria Dominical de las Culturas es un proyecto de largo aliento que es realizado en la temporada de poca lluvia en el municipio. Con una frecuencia semanal (Domingos) la Feria se inicia en el mes de abril y se extiende hasta el mes de octubre. El público objetivo de la Feria abarca todos los segmentos etáreos de la población del municipio, teniendo contenidos especializados para cada segmento, desde público infantil, hasta público de la tercera edad. Se utiliza el espacio de la Feria para brindar una oferta cultural, artística, educativa así como un carácter social. Se brinda espacio para artistas de todas las ramas. Se otorga espacio para la promoción y difusión de artistas consagrados como también sirve de plataforma para artistas nóveles
- (1) Por motivos climatológicos (lluvia) la gestión 2018 tuvo que suspender dos ferias del mes de junio
- (2) El número de personas que asistieron a las ferias dominicales es aproximado, se calcula en base a la demanda de asientos y número de personas en los juegos y stands participantes
- (3) La gestión 2020 no se realizaron Ferias Dominicales por la Pandemia de COVID-19 y las restricciones
- (4) De la gestión 2021 a la gestión 2023 se han realizado solamente las Ferias Culturales Dominicales de Mil Colores, las cuales implican una mayor inversión logística y económica
- (5) En la gestión 2024, se implementaron las Ferias Culturales Dominicales de El Prado, utilizando solamente el paseo de El Prado, lo cual incrementó el número de ferias sin embargo la asistencia es reducida

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c429-personas-que-asistieron-a-las-ferias-dominicales-paseo-el-prado/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=429&o=c`, API `GET cuadro/429`).
