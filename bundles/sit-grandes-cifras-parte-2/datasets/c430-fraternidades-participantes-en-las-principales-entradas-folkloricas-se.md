---
type: Dataset
title: FRATERNIDADES PARTICIPANTES EN LAS PRINCIPALES ENTRADAS FOLKLÓRICAS SEGÚN MACRODISTRITO
description: 'MUNICIPIO DE LA PAZ: FRATERNIDADES PARTICIPANTES EN LAS PRINCIPALES ENTRADAS FOLKLÓRICAS
  SEGÚN MACRODISTRITO, 2010 - 2022 (p) ((En número de fraternidades)). Fuente: Secretaría Municipal de
  Culturas - Dirección de Producción de la Diversidad Cultural y Patrimonio Inmaterial.'
resource: /nodes/c430-fraternidades-participantes-en-las-principales-entradas-folkloricas-se/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c430-fraternidades-participantes-en-las-principales-entradas-folkloricas-se/datapackage.yaml
  title: Contrato Frictionless Data Package de FRATERNIDADES PARTICIPANTES EN LAS PRINCIPALES ENTRADAS
    FOLKLÓRICAS SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=430&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=430
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c430-fraternidades-participantes-en-las-principales-entradas-folkloricas-se/datapackage.yaml
    sha256: bea5bbf06d95057e2575a012e79ee8f63d4595f06faa38e4ee766535c3a5f32a
  distributions:
  - path: /nodes/c430-fraternidades-participantes-en-las-principales-entradas-folkloricas-se/data.csv
    sha256: ebcd4dff480eb561b29da8eb31a6869f8611b7cdeac01e50a4cc75f505bb5154
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# FRATERNIDADES PARTICIPANTES EN LAS PRINCIPALES ENTRADAS FOLKLÓRICAS SEGÚN MACRODISTRITO

MUNICIPIO DE LA PAZ: FRATERNIDADES PARTICIPANTES EN LAS PRINCIPALES ENTRADAS FOLKLÓRICAS SEGÚN MACRODISTRITO, 2010 - 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `430` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Producción de la Diversidad Cultural y Patrimonio Inmaterial
- **Unidad de medida:** (En número de fraternidades)
- **Última actualización SIT:** `2026-09-14T21:15:58.461Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c430-fraternidades-participantes-en-las-principales-entradas-folkloricas-se/datapackage.yaml) y [`data.csv`](../nodes/c430-fraternidades-participantes-en-las-principales-entradas-folkloricas-se/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La Entrada de Pepinos y Farándula del Carnaval de la gestión 2011 fue suspendida
- (1) Comparsas
- (2) La gestión 2020 no se realizaron Entradas por las restricciones sanitarias debido a la pandemia de COVID-19
- (3) La gestión 2021 no se realizaron Entradas por las restricciones sanitarias debido a la pandemia de COVID-19
- (4) A partir de la gestión 2022, se apoyaron las entradas de acuerdo a la solicitud de la Federación Folclórica Departamental de La Paz, El Alto y las 20 provincias

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c430-fraternidades-participantes-en-las-principales-entradas-folkloricas-se/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=430&o=c`, API `GET cuadro/430`).
