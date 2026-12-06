---
type: Dataset
title: EDUCADORES URBANOS (CEBRAS)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EDUCADORES URBANOS (CEBRAS), 2010 - 2021 (p) ((En
  número)). Fuente: Secretaría Municipal de Culturas y Turismo - Dirección de Formación Cultural y Fomento
  a la Ciudadanía.'
resource: /nodes/c528-educadores-urbanos-cebras/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c528-educadores-urbanos-cebras/datapackage.yaml
  title: Contrato Frictionless Data Package de EDUCADORES URBANOS (CEBRAS)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=528&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=528
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c528-educadores-urbanos-cebras/datapackage.yaml
    sha256: 5c1c0e6cb0f080d24377ded6a998446fcdfc8fcebec69f690b2ccb12828d2cc2
  distributions:
  - path: /nodes/c528-educadores-urbanos-cebras/data.csv
    sha256: 4a0678b6f53075c47eab9088b8eaea0fc88fc4c591f14a23cd4e8bcddf97cbd1
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# EDUCADORES URBANOS (CEBRAS)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: EDUCADORES URBANOS (CEBRAS), 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `528` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas y Turismo - Dirección de Formación Cultural y Fomento a la Ciudadanía
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-11-17T15:02:30.671Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c528-educadores-urbanos-cebras/datapackage.yaml) y [`data.csv`](../nodes/c528-educadores-urbanos-cebras/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Al inicio de cada gestión se firma un convenio con las Fundaciones para el programa "Educadores Urbanos (Cebras)" en el cual se define el número de incorporaciones (jóvenes)
- (2) En la gestión 2022 Las Fundaciones Alalay aportó con 12 jóvenes y Fundación Wiphala con 10 jóvenes voluntarios haciendo un total de 22 el resto de jóvenes fueron incorporados por convocatoria abierta
- (3) En la gestión 2023 las Fundaciones Alalay aportó con 3 jóvenes, fundación arco iris con 17, Whipala 10 y Vision Mundial con 1 voluntario. el resto de jóvenes voluntarios fueron incorporados por convocatoria abierta
- (4) En la gestión 2024 las Fundaciones Alalay aportó con 6 jóvenes, fundación arco iris con 12, Whipala 10 y Vision Mundial con 2 voluntario. el resto de jóvenes voluntarios fueron incorporados por convocatoria abierta
- Nota 5: En la gestión 2025, la tuición de todo lo concerniente con Cultura Ciudadana pasó a dependencias de la la Secretaria Municipal de Movilidad y Seguridad Ciudadana (SMMSC), acorde al DM 14/2025.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c528-educadores-urbanos-cebras/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=528&o=c`, API `GET cuadro/528`).
