---
type: Dataset
title: ANIMALES DEL ZOOLÓGICO MUNICIPAL POR NÚMERO DE ESPECIES Y ANIMALES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ANIMALES DEL ZOOLÓGICO MUNICIPAL POR NÚMERO DE ESPECIES
  Y ANIMALES, 2010 - 2021 (p) ((En número)). Fuente: Bioparque Municipal Vesty Pakos.'
resource: /nodes/c36-animales-del-zoologico-municipal-por-numero-de-especies-y-animales/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c36-animales-del-zoologico-municipal-por-numero-de-especies-y-animales/datapackage.yaml
  title: Contrato Frictionless Data Package de ANIMALES DEL ZOOLÓGICO MUNICIPAL POR NÚMERO DE ESPECIES
    Y ANIMALES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=36&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=36
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c36-animales-del-zoologico-municipal-por-numero-de-especies-y-animales/datapackage.yaml
    sha256: d6c539907176b2c4b4d34eb60f363261ba582de015c14812011b6d53df6932f7
  distributions:
  - path: /nodes/c36-animales-del-zoologico-municipal-por-numero-de-especies-y-animales/data.csv
    sha256: 6b7cf2b41153450e3c215e5413142285619f60162cce9b707df540ee41927e56
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ANIMALES DEL ZOOLÓGICO MUNICIPAL POR NÚMERO DE ESPECIES Y ANIMALES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ANIMALES DEL ZOOLÓGICO MUNICIPAL POR NÚMERO DE ESPECIES Y ANIMALES, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `36` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Bioparque Municipal Vesty Pakos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-19T21:20:16.330Z`
- **Registros extraídos:** 32 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c36-animales-del-zoologico-municipal-por-numero-de-especies-y-animales/datapackage.yaml) y [`data.csv`](../nodes/c36-animales-del-zoologico-municipal-por-numero-de-especies-y-animales/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir del mes de junio de 2015, el Zoológico Municipal Vesty Pakos, pasó a depender de la Dirección de Empresas Entidades y Servicios Públicos
- Nota 2: En el mes de marzo de 2020 el Ministerio de Medio Ambiente y Aguas otorga la Licencia de Funcionamiento como "Bioparque Municipal Vesty Pakos"
- Nota 3: En la gestión 2022 se puede notar las cantidades que ha disminuido, esto por decesos, liberación de animales, por lo tanto el flujo poblacional de animales es dinámico
- Nota 4: El Bioparque Municipal Vesty Pakos al ser actualmente un centro de custodia de fauna silvestre y ya no un zoológico, ha adoptado los criterios técnicos estandarizados de manejo de fauna silvestre que establece el ALPZA (Asociación Latinoamericana de Parques, zoológicos y acuarios).
- Nota 5: El Bioparque Municipal Vesty Pakos, en la actualidad alberga solo especies que son nativas de la fauna de Bolivia y no así especies de otros países y continentes

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c36-animales-del-zoologico-municipal-por-numero-de-especies-y-animales/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=36&o=c`, API `GET cuadro/36`).
