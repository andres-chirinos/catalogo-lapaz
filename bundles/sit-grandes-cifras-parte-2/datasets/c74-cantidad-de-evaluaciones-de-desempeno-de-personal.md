---
type: Dataset
title: CANTIDAD DE EVALUACIONES DE DESEMPEÑO DE PERSONAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE EVALUACIONES DE DESEMPEÑO DE PERSONAL
  SEGÚN GESTIÓN, 2010 - 2022 ((En número)). Fuente: Secretaría Municipal de Adminstración y Finanzas -
  Dirección de Gestión de Recursos Humanos.'
resource: /nodes/c74-cantidad-de-evaluaciones-de-desempeno-de-personal/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c74-cantidad-de-evaluaciones-de-desempeno-de-personal/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE EVALUACIONES DE DESEMPEÑO DE PERSONAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=74&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=74
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c74-cantidad-de-evaluaciones-de-desempeno-de-personal/datapackage.yaml
    sha256: e12bc99239c3edf58309ba848b23e3ace808bdd6ca035694577406242aee3e23
  distributions:
  - path: /nodes/c74-cantidad-de-evaluaciones-de-desempeno-de-personal/data.csv
    sha256: 596fd59b9153d1e5ca3b844c70c236aa2edd0b0e130463fab73596783eef1fee
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE EVALUACIONES DE DESEMPEÑO DE PERSONAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE EVALUACIONES DE DESEMPEÑO DE PERSONAL SEGÚN GESTIÓN, 2010 - 2022.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `74` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Adminstración y Finanzas - Dirección de Gestión de Recursos Humanos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-26T19:07:46.447Z`
- **Registros extraídos:** 168 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c74-cantidad-de-evaluaciones-de-desempeno-de-personal/datapackage.yaml) y [`data.csv`](../nodes/c74-cantidad-de-evaluaciones-de-desempeno-de-personal/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Se efectuó la modificación de personal no habilitado en ambos procesos de Evaluación de Desempeño 2021
- Nota 2: Decreto Edil Nº 003/2022 de 22 de noviembre de 2022, aprueba el RE-SAP del Organo Ejecutivo del GAMLP, establece UNA Evaluación del Desempeño por cada gestión
- s.f.: Sin información
- (p) Una vez que se realice la Evaluacion del desempeño de cargara los datos.

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c74-cantidad-de-evaluaciones-de-desempeno-de-personal/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=74&o=c`, API `GET cuadro/74`).
