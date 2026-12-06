---
type: Dataset
title: INVERSIÓN PROGRAMADA Y EJECUTADA EN CONSTRUCCIÓN, REFACCIÓN Y OTROS EN EL ZOOLÓGICO MUNICIPAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN CONSTRUCCIÓN,
  REFACCIÓN Y OTROS EN EL ZOOLÓGICO MUNICIPAL, 2010 - 2021 (p) ((En bolivianos)). Fuente: Bioparque Municipal
  Vesty Pakos.'
resource: /nodes/c40-inversion-programada-y-ejecutada-en-construccion-refaccion-y-otros-en-e/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c40-inversion-programada-y-ejecutada-en-construccion-refaccion-y-otros-en-e/datapackage.yaml
  title: Contrato Frictionless Data Package de INVERSIÓN PROGRAMADA Y EJECUTADA EN CONSTRUCCIÓN, REFACCIÓN
    Y OTROS EN EL ZOOLÓGICO MUNICIPAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=40&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=40
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c40-inversion-programada-y-ejecutada-en-construccion-refaccion-y-otros-en-e/datapackage.yaml
    sha256: f16985e27e22e7325343e464feb8ac4b990d1f3bdf4c968b87a73270349329ea
  distributions:
  - path: /nodes/c40-inversion-programada-y-ejecutada-en-construccion-refaccion-y-otros-en-e/data.csv
    sha256: 5c82b01e2c92d79b59ec01ef9ba363abcf049a406be9ce7534ab3a495567451d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# INVERSIÓN PROGRAMADA Y EJECUTADA EN CONSTRUCCIÓN, REFACCIÓN Y OTROS EN EL ZOOLÓGICO MUNICIPAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: INVERSIÓN PROGRAMADA Y EJECUTADA EN CONSTRUCCIÓN, REFACCIÓN Y OTROS EN EL ZOOLÓGICO MUNICIPAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `40` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Bioparque Municipal Vesty Pakos
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-10-20T17:45:52.918Z`
- **Registros extraídos:** 128 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c40-inversion-programada-y-ejecutada-en-construccion-refaccion-y-otros-en-e/datapackage.yaml) y [`data.csv`](../nodes/c40-inversion-programada-y-ejecutada-en-construccion-refaccion-y-otros-en-e/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir del mes de junio 2015, el Zoológico Municipal Vesty Pakos, pasó a depender de la Dirección de Empresas Entidades y Servicios Públicos
- Nota 2: En el mes de marzo de 2020 el Ministerio de Medio Ambiente y Aguas otorga la Licencia de Funcionamiento como "Bioparque Municipal Vesty Pakos"

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c40-inversion-programada-y-ejecutada-en-construccion-refaccion-y-otros-en-e/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=40&o=c`, API `GET cuadro/40`).
