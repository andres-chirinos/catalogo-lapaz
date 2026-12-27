---
type: Dataset
title: ESTADO DE SITUACIÓN DE AUTORIZACIONES PARA EJECUCION DE OBRAS CIVILES POR EMPRESAS DE SERVICIOS
  SEGÚN EMPRESA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTADO DE SITUACIÓN DE LA FISCALIZACIÓN DE AUTORIZACIONES
  PARA EMPRESAS DE SERVICIOS SEGÚN EMPRESA, 2011 - 2021 (p) ((En m2 autorizados)). Fuente: SISTEMA DE
  REGULACION MUNICIPAL.'
resource: /nodes/c212-estado-de-situacion-de-autorizaciones-para-ejecucion-de-obras-civiles/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c212-estado-de-situacion-de-autorizaciones-para-ejecucion-de-obras-civiles/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTADO DE SITUACIÓN DE AUTORIZACIONES PARA EJECUCION DE
    OBRAS CIVILES POR EMPRESAS DE SERVICIOS SEGÚN EMPRESA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=212&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=212
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c212-estado-de-situacion-de-autorizaciones-para-ejecucion-de-obras-civiles/datapackage.yaml
    sha256: 6f4ad0a3791b69af915517f7f29b1b674c9b8fc077bce39af10dd95ad7375a47
  distributions:
  - path: /nodes/c212-estado-de-situacion-de-autorizaciones-para-ejecucion-de-obras-civiles/data.csv
    sha256: 7bfd34267c7c03f091b0da569dbc3eefeef4db1dfe74b04210e86e1110f93d85
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# ESTADO DE SITUACIÓN DE AUTORIZACIONES PARA EJECUCION DE OBRAS CIVILES POR EMPRESAS DE SERVICIOS SEGÚN EMPRESA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTADO DE SITUACIÓN DE LA FISCALIZACIÓN DE AUTORIZACIONES PARA EMPRESAS DE SERVICIOS SEGÚN EMPRESA, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `212` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** SISTEMA DE REGULACION MUNICIPAL
- **Unidad de medida:** (En m2 autorizados)
- **Última actualización SIT:** `2026-10-14T20:51:30.243Z`
- **Registros extraídos:** 330 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c212-estado-de-situacion-de-autorizaciones-para-ejecucion-de-obras-civiles/datapackage.yaml) y [`data.csv`](../nodes/c212-estado-de-situacion-de-autorizaciones-para-ejecucion-de-obras-civiles/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) DELAPAZ fue constituida el 12 de marzo de 2013 combinando el nombre de la razón social antes denominada ELECTROPAZ
- (2) CIUDADANOS/COMERCIOS-DELAPAZ desde la promulgación de la LM 52 y su Reglamento DM 004/2024 - los ciudadanos no pueden realizar solicitudes para ejecución de obras de servicios - desde el decreto 19/20217 se autorizan las conexiones de anaqueles eléctricos en coordinación con DELAPAZ Y USES
- (3) NUEVAS EMPRESAS, se registraron a partir de la promulgación de la LM 52 y su Reglamento DM 006/2014 en abril 2014, posteriormente el DM 029/2028 De Fecha 16 de noviembre de 2017
- m2: Metros cuadrados

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c212-estado-de-situacion-de-autorizaciones-para-ejecucion-de-obras-civiles/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=212&o=c`, API `GET cuadro/212`).
