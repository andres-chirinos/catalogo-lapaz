---
type: Dataset
title: REFACCIÓN, AMPLIACIÓN Y EQUIPAMIENTO DE AMBIENTES PARA VISITANTES EN EL ZOOLÓGICO MUNICIPAL
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REFACCIÓN, AMPLIACIÓN Y EQUIPAMIENTO DE AMBIENTES
  PARA VISITANTES EN EL ZOOLÓGICO MUNICIPAL, 2010 - 2021 (p) ((En número)). Fuente: Bioparque Municipal
  Vesty Pakos.'
resource: /nodes/c37-refaccion-ampliacion-y-equipamiento-de-ambientes-para-visitantes-en-el/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c37-refaccion-ampliacion-y-equipamiento-de-ambientes-para-visitantes-en-el/datapackage.yaml
  title: Contrato Frictionless Data Package de REFACCIÓN, AMPLIACIÓN Y EQUIPAMIENTO DE AMBIENTES PARA
    VISITANTES EN EL ZOOLÓGICO MUNICIPAL
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=37&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=37
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c37-refaccion-ampliacion-y-equipamiento-de-ambientes-para-visitantes-en-el/datapackage.yaml
    sha256: 6e06059af84ddae35d5c5f47f8490a8579328e5b35a912b98056610586727402
  distributions:
  - path: /nodes/c37-refaccion-ampliacion-y-equipamiento-de-ambientes-para-visitantes-en-el/data.csv
    sha256: 7329adffe83f9369de2f1c2fab168eb7a5e40a417dada5aaafac63e48d565877
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# REFACCIÓN, AMPLIACIÓN Y EQUIPAMIENTO DE AMBIENTES PARA VISITANTES EN EL ZOOLÓGICO MUNICIPAL

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: REFACCIÓN, AMPLIACIÓN Y EQUIPAMIENTO DE AMBIENTES PARA VISITANTES EN EL ZOOLÓGICO MUNICIPAL, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `37` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Bioparque Municipal Vesty Pakos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-20T18:23:26.058Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c37-refaccion-ampliacion-y-equipamiento-de-ambientes-para-visitantes-en-el/datapackage.yaml) y [`data.csv`](../nodes/c37-refaccion-ampliacion-y-equipamiento-de-ambientes-para-visitantes-en-el/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir del mes de junio de 2015, el Zoológico Municipal Vesty Pakos, pasó a depender de la Dirección de Empresas Entidades y Servicios Públicos
- Nota 2: En el mes de marzo de 2020 el Ministerio de Medio Ambiente y Aguas otorga la Licencia de Funcionamiento como "Bioparque Municipal Vesty Pakos"
- Nota 3: El Bioparque Municipal Vesty Pakos prioriza la reutilización de materiales en las labores de mantenimiento y refacción de sus ambientes, como estrategia de optimización de recursos
- Nota 4: Las obras de infraestructura (construcción, ampliación, equipamiento, refacción y mantenimiento) es ejecutada de manera directa por el personal especializado del Bioparque Municipal Vesty Pakos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c37-refaccion-ampliacion-y-equipamiento-de-ambientes-para-visitantes-en-el/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=37&o=c`, API `GET cuadro/37`).
