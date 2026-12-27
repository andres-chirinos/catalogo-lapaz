---
type: Dataset
title: PRODUCCIÓN DE PLANTINES EN VIVERO PARA LA FORESTACIÓN DEL EX-RELLENO SANITARIO DE MALLASA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRODUCCIÓN DE PLANTINES EN VIVERO PARA LA FORESTACIÓN
  DEL EX-RELLENO SANITARIO DE MALLASA, 2011 - 2021 (p) ((En unidades)). Fuente: Empresa Municipal de Áreas
  Verdes, Parques y Forestación.'
resource: /nodes/c556-produccion-de-plantines-en-vivero-para-la-forestacion-del-ex-relleno-s/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c556-produccion-de-plantines-en-vivero-para-la-forestacion-del-ex-relleno-s/datapackage.yaml
  title: Contrato Frictionless Data Package de PRODUCCIÓN DE PLANTINES EN VIVERO PARA LA FORESTACIÓN DEL
    EX-RELLENO SANITARIO DE MALLASA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=556&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=556
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c556-produccion-de-plantines-en-vivero-para-la-forestacion-del-ex-relleno-s/datapackage.yaml
    sha256: 4a295650a947cb3110d77aa84770ec615413fce22664230f31c093c05877e57d
  distributions:
  - path: /nodes/c556-produccion-de-plantines-en-vivero-para-la-forestacion-del-ex-relleno-s/data.csv
    sha256: 4dc0833d4bc7ee7329242ca92485c20829f1ae5b401f64e0156f6d0d0c00ab2a
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2021-12-31'
---

# PRODUCCIÓN DE PLANTINES EN VIVERO PARA LA FORESTACIÓN DEL EX-RELLENO SANITARIO DE MALLASA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRODUCCIÓN DE PLANTINES EN VIVERO PARA LA FORESTACIÓN DEL EX-RELLENO SANITARIO DE MALLASA, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `556` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Empresa Municipal de Áreas Verdes, Parques y Forestación
- **Unidad de medida:** (En unidades)
- **Última actualización SIT:** `2026-09-21T20:48:25.782Z`
- **Registros extraídos:** 132 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c556-produccion-de-plantines-en-vivero-para-la-forestacion-del-ex-relleno-s/datapackage.yaml) y [`data.csv`](../nodes/c556-produccion-de-plantines-en-vivero-para-la-forestacion-del-ex-relleno-s/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Las diferentes especies producidas en el vivero del Ex Relleno son plantadas en el área del ex relleno
- Nota 2: A partir del 1° de julio de 2018, EMAVERDE se hizo cargo de la administración del Ex Relleno Sanitario de Mallasa
- Nota 3: EMAVERDE termina su contrato de Administración del Ex relleno el 30 de junio de 2021 por lo que ya no se realiza el trabajo de producción en vivero, haciéndose cargo la Secretaría Municipal de Gestión Ambiental y Energías Renovables de la Administración
- Nota 4: EMAVERDE inicia su contrato de Administración del Ex relleno el 1 de septiembre de 2022, sin embargo, ya no se realiza el trabajo de producción en vivero
- (1) En julio de 2018 no se cuenta con producción debido a la transición de los predios del Ex Relleno Sanitario de Mallasa a EMAVERDE
- (2) En la gestión 2020 los meses de abril, julio y septiembre no hubo producción de plantines porque se realizaron labores culturales (deshierbe, poda de raíces, control fitosanitario y aplicación de abono foliar)
- (3) Desde julio de 2021, EMAVERDE deja de administrar el Ex relleno Sanitario de Mallasa, por lo que no se cuenta con información de la producción en este espacio para los meses siguientes
- (4) En la gestión 2025, EMAVERDE realiza trabajos en el Ex Relleno de Mallasa de control y monitoreo ambiental, estabilización de suelos, revegetación con especies nativas y conversión en áreas verdes funcionales. No realiza producción de plantines de las especies arbustivas y forestales en este espacio
- EMAVERDE: Empresa Municipal de Áreas Verdes, Parques y Forestación

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c556-produccion-de-plantines-en-vivero-para-la-forestacion-del-ex-relleno-s/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=556&o=c`, API `GET cuadro/556`).
