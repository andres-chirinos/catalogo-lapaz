---
type: Dataset
title: POBLACIÓN QUE SE ENCUENTRA DENTRO DE LA COBERTURA DE LAS REDES DE SERVICIOS DE SALUD (1) (2)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: POBLACIÓN QUE SE ENCUENTRA DENTRO DE LA COBERTURA
  DE LAS REDES DE SERVICIOS DE SALUD (1) (2), 2010 - 2021 (p) ((En número de personas)). Fuente: Secretaría
  Municipal de Desarrollo Humano - Dirección de Salud y Deportes.'
resource: /nodes/c165-poblacion-que-se-encuentra-dentro-de-la-cobertura-de-las-redes-de-serv/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c165-poblacion-que-se-encuentra-dentro-de-la-cobertura-de-las-redes-de-serv/datapackage.yaml
  title: Contrato Frictionless Data Package de POBLACIÓN QUE SE ENCUENTRA DENTRO DE LA COBERTURA DE LAS
    REDES DE SERVICIOS DE SALUD (1) (2)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=165&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=165
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c165-poblacion-que-se-encuentra-dentro-de-la-cobertura-de-las-redes-de-serv/datapackage.yaml
    sha256: 5ba326479eb52a2e533d6183533d42757404de3bf9d7dbc75485741357345c2e
  distributions:
  - path: /nodes/c165-poblacion-que-se-encuentra-dentro-de-la-cobertura-de-las-redes-de-serv/data.csv
    sha256: 09b310c3b1c5bb026528e1e256b653418bfca4c4c550b3e2f142c6f5784de81b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# POBLACIÓN QUE SE ENCUENTRA DENTRO DE LA COBERTURA DE LAS REDES DE SERVICIOS DE SALUD (1) (2)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: POBLACIÓN QUE SE ENCUENTRA DENTRO DE LA COBERTURA DE LAS REDES DE SERVICIOS DE SALUD (1) (2), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `165` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-05-26T14:49:21.019Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c165-poblacion-que-se-encuentra-dentro-de-la-cobertura-de-las-redes-de-serv/datapackage.yaml) y [`data.csv`](../nodes/c165-poblacion-que-se-encuentra-dentro-de-la-cobertura-de-las-redes-de-serv/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Las redes de servicios de salud están conformadas por un conjunto de establecimientos de salud de primer, segundo y tercer nivel
- (2) La población beneficiada es estimada y proporcionada por el SEDES La Paz
- SEDES: Servicio Departamental de Salud

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c165-poblacion-que-se-encuentra-dentro-de-la-cobertura-de-las-redes-de-serv/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=165&o=c`, API `GET cuadro/165`).
