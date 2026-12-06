---
type: Dataset
title: RECAUDACIONES OBTENIDAS POR EL ZOOLÓGICO MUNICIPAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIONES OBTENIDAS POR EL ZOOLÓGICO MUNICIPAL
  2010 - 2021 (p) ((En bolivianos)). Fuente: Bioparque Municipal Vesty Pakos.'
resource: /nodes/c38-recaudaciones-obtenidas-por-el-zoologico-municipal/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c38-recaudaciones-obtenidas-por-el-zoologico-municipal/datapackage.yaml
  title: Contrato Frictionless Data Package de RECAUDACIONES OBTENIDAS POR EL ZOOLÓGICO MUNICIPAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=38&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=38
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c38-recaudaciones-obtenidas-por-el-zoologico-municipal/datapackage.yaml
    sha256: ae360b5b304ac5d12c60c1b70f210ab0ed92242a760170865271a67bfecba8be
  distributions:
  - path: /nodes/c38-recaudaciones-obtenidas-por-el-zoologico-municipal/data.csv
    sha256: b51dc0ae811b5eeb85207f2d8085ec058f5e11c2d2f1db62fdde075683660c9b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# RECAUDACIONES OBTENIDAS POR EL ZOOLÓGICO MUNICIPAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: RECAUDACIONES OBTENIDAS POR EL ZOOLÓGICO MUNICIPAL 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `38` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Bioparque Municipal Vesty Pakos
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-10-19T22:51:27.515Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c38-recaudaciones-obtenidas-por-el-zoologico-municipal/datapackage.yaml) y [`data.csv`](../nodes/c38-recaudaciones-obtenidas-por-el-zoologico-municipal/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir del mes de junio de 2015, el Zoológico Municipal Vesty Pakos, pasó a depender de la Dirección de Empresas Entidades y Servicios Públicos
- Nota 2: En el mes de marzo de 2020 el Ministerio de Medio Ambiente y Aguas otorga la Licencia de Funcionamiento como "Bioparque Municipal Vesty Pakos"
- Nota 3: Del 18 de marzo al 25 de septiembre de 2020 el Bioparque Municipal Vesty Pakos no atendió a visitantes por la emergencia sanitaria COVID-19
- Nota 4: En la gestión 2022, se efectuó el ajuste de los datos de acuerdo con los registros oficiales y documentación física del Bioparque. Asimismo, el servicio de atención al público fue suspendido en el mes de junio debido a un cambio de administración
- Nota 5: A partir del último trimestre de 2023, los días domingos se implemento las visitas auto guiadas
- Nota 6: Durante el mes de marzo de la gestión 2024, se implementó la modalidad de visitas auto guiadas durante los fines de semana (sábados y domingos)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c38-recaudaciones-obtenidas-por-el-zoologico-municipal/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=38&o=c`, API `GET cuadro/38`).
