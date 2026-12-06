---
type: Dataset
title: RECOLECCIÓN Y TRANSPORTE DE RESIDUOS DE PODA (1), A LOS RELLENOS SANITARIOS DE MALLASA, NUEVO JARDIN
  ALPACOMA Y SAK´A CHURU
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECOLECCIÓN Y TRANSPORTE DE RESIDUOS DE PODA (1),
  A LOS RELLENOS SANITARIOS DE MALLASA, NUEVO JARDIN ALPACOMA Y SAK´A CHURU, SEGÚN MES, 2011 - 2021 (p)
  ((En toneladas)). Fuente: Fuente: Sistema de Regulación y Supervisión Municipal.'
resource: /nodes/c511-recoleccion-y-transporte-de-residuos-de-poda-1-a-los-rellenos-sanitari/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c511-recoleccion-y-transporte-de-residuos-de-poda-1-a-los-rellenos-sanitari/datapackage.yaml
  title: Contrato Frictionless Data Package de RECOLECCIÓN Y TRANSPORTE DE RESIDUOS DE PODA (1), A LOS
    RELLENOS SANITARIOS DE MALLASA, NUEVO JARDIN ALPACOMA Y SAK´A CHURU
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=511&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=511
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c511-recoleccion-y-transporte-de-residuos-de-poda-1-a-los-rellenos-sanitari/datapackage.yaml
    sha256: 7a9745c554954f54d61db772b12c3d5362ab6cbf16e9aad45660e47819e5e86c
  distributions:
  - path: /nodes/c511-recoleccion-y-transporte-de-residuos-de-poda-1-a-los-rellenos-sanitari/data.csv
    sha256: 9b4b7a013b61a94c500628ca54cdae71387dd02a0891f5aadecfecb7435d81ae
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# RECOLECCIÓN Y TRANSPORTE DE RESIDUOS DE PODA (1), A LOS RELLENOS SANITARIOS DE MALLASA, NUEVO JARDIN ALPACOMA Y SAK´A CHURU

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECOLECCIÓN Y TRANSPORTE DE RESIDUOS DE PODA (1), A LOS RELLENOS SANITARIOS DE MALLASA, NUEVO JARDIN ALPACOMA Y SAK´A CHURU, SEGÚN MES, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `511` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Fuente: Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En toneladas)
- **Última actualización SIT:** `2026-10-14T21:36:48.096Z`
- **Registros extraídos:** 180 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c511-recoleccion-y-transporte-de-residuos-de-poda-1-a-los-rellenos-sanitari/datapackage.yaml) y [`data.csv`](../nodes/c511-recoleccion-y-transporte-de-residuos-de-poda-1-a-los-rellenos-sanitari/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) Corresponde a los Residuos del corte de Árboles o Arbustos, que son llevados al Ex - Relleno Sanitario de Mallasa, por ser material orgánico para la elaboración de composta
- (2) A partir del mes de julio de 2018, la Empresa Municipal de Áreas Verdes, se hizo cargo de la administración del Ex Relleno Sanitario de Mallasa; por lo que de manera temporal, se permitió el ingreso de restos de poda y jardinería al Relleno Sanitario Nuevo Jardín Alpacoma
- (3) En el año 2019 hasta el 21 de agosto los restos de poda fueron ingresados al relleno sanitario Nuevo Jardín Alpacoma y posteriormente fueron ingresados al relleno sanitario de Sak´a Churu
- (4) El mes de marzo del 2023 solo ingreso residuos sólidos de poda al Relleno Sanitario de Nuevo Jardín Alpacoma y Sak´a Churu

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c511-recoleccion-y-transporte-de-residuos-de-poda-1-a-los-rellenos-sanitari/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=511&o=c`, API `GET cuadro/511`).
