---
type: Dataset
title: POBLACIÓN DE INGRESO DEL ALBERGUE DEL BICENTENARIO BOLIVIA SOLIDARIA POR GRUPO ETARIO MENSUAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: POBLACIÓN DE INGRESO DEL ALBERGUE DEL BICENTENARIO
  BOLIVIA SOLIDARIA (1) POR GRUPO ETARIO MENSUAL, 2015 - 2021 (p) ((En número)). Fuente: Secretaria Municipal
  de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal.'
resource: /nodes/c134-poblacion-de-ingreso-del-albergue-del-bicentenario-bolivia-solidaria-p/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c134-poblacion-de-ingreso-del-albergue-del-bicentenario-bolivia-solidaria-p/datapackage.yaml
  title: Contrato Frictionless Data Package de POBLACIÓN DE INGRESO DEL ALBERGUE DEL BICENTENARIO BOLIVIA
    SOLIDARIA POR GRUPO ETARIO MENSUAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=134&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=134
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c134-poblacion-de-ingreso-del-albergue-del-bicentenario-bolivia-solidaria-p/datapackage.yaml
    sha256: 3d181d1e98e7a7e5ac364a8da85a6ba93f4445266b2a7c310f97424c5fc90cd4
  distributions:
  - path: /nodes/c134-poblacion-de-ingreso-del-albergue-del-bicentenario-bolivia-solidaria-p/data.csv
    sha256: 0205a1c15bb77a8d6f2dbc954c66c7d534d1fd2bbc98df947a58a887bad49bee
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2025-12-31'
---

# POBLACIÓN DE INGRESO DEL ALBERGUE DEL BICENTENARIO BOLIVIA SOLIDARIA POR GRUPO ETARIO MENSUAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: POBLACIÓN DE INGRESO DEL ALBERGUE DEL BICENTENARIO BOLIVIA SOLIDARIA (1) POR GRUPO ETARIO MENSUAL, 2015 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `134` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Defensoría Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T15:19:35.247Z`
- **Registros extraídos:** 715 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c134-poblacion-de-ingreso-del-albergue-del-bicentenario-bolivia-solidaria-p/datapackage.yaml) y [`data.csv`](../nodes/c134-poblacion-de-ingreso-del-albergue-del-bicentenario-bolivia-solidaria-p/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: El Albergue del Bicentenario Bolivia Solidaria, brinda protección y atención integral con calidad y calidez a niñas, niños y adolescentes que se encuentran en situación de riesgo y abandono
- (1) Lactantes: De 0 a 12 meses
- (2) Infantes: De 1 a 2 años
- (3) Párvulos: De 3 a 6 años
- (4) Preadolescentes: De 7 a 12 años
- (5) Adolescentes: De 13 a 17 años

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c134-poblacion-de-ingreso-del-albergue-del-bicentenario-bolivia-solidaria-p/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=134&o=c`, API `GET cuadro/134`).
