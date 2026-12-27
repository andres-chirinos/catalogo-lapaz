---
type: Dataset
title: CONCENTRACIÓN, EN PROMEDIO ANUAL, DE MATERIAL PARTICULADO EN SUSPENSIÓN (PM10) SEGÚN ESTACIÓN DE
  MONITOREO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONCENTRACIÓN, EN PROMEDIO ANUAL, DE MATERIAL PARTICULADO
  EN SUSPENSIÓN (PM10) SEGÚN ESTACIÓN DE MONITOREO, 2010 - 2021 (p) ((En µg/m3)). Fuente: Autoridad Ambiental
  Municipal.'
resource: /nodes/c493-concentracion-en-promedio-anual-de-material-particulado-en-suspension/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c493-concentracion-en-promedio-anual-de-material-particulado-en-suspension/datapackage.yaml
  title: Contrato Frictionless Data Package de CONCENTRACIÓN, EN PROMEDIO ANUAL, DE MATERIAL PARTICULADO
    EN SUSPENSIÓN (PM10) SEGÚN ESTACIÓN DE MONITOREO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=493&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=493
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c493-concentracion-en-promedio-anual-de-material-particulado-en-suspension/datapackage.yaml
    sha256: 6d395309f52c67f25d9b9657aa3c4b751976556f53cab474d1589606585c3744
  distributions:
  - path: /nodes/c493-concentracion-en-promedio-anual-de-material-particulado-en-suspension/data.csv
    sha256: f6b39560183fa1e7a9ad5ea331d7e923516316e48d0e0153b44b8a6267f68527
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CONCENTRACIÓN, EN PROMEDIO ANUAL, DE MATERIAL PARTICULADO EN SUSPENSIÓN (PM10) SEGÚN ESTACIÓN DE MONITOREO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CONCENTRACIÓN, EN PROMEDIO ANUAL, DE MATERIAL PARTICULADO EN SUSPENSIÓN (PM10) SEGÚN ESTACIÓN DE MONITOREO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `493` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Autoridad Ambiental Municipal
- **Unidad de medida:** (En µg/m3)
- **Última actualización SIT:** `2026-11-19T19:21:28.271Z`
- **Registros extraídos:** 64 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c493-concentracion-en-promedio-anual-de-material-particulado-en-suspension/datapackage.yaml) y [`data.csv`](../nodes/c493-concentracion-en-promedio-anual-de-material-particulado-en-suspension/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El valor guía anual es 50 µg/m3, según el RMCA y 20 µg/m3 según las guías de calidad de aire de la OMS - Actualización mundial 2005
- Nota 2: Se denomina PM10 a pequeñas partículas sólidas o líquidas de polvo, cenizas, hollín, partículas metálicas, cemento o polen, dispersas en la atmósfera, y cuyo diámetro es menor que 10 µm (1 micrómetro corresponde la milésima parte de 1 milímetro). Están formadas principalmente por compuestos inorgánicos como silicatos y aluminatos, metales pesados entre otros, y material orgánico asociado a partículas de carbono (hollín)
- Nota 3: Los datos registrados son evaluados en condiciones Normales de Presión (1 atm) y Temperatura (25°C)
- Nota 4: En la gestión 2024, se realizó el cambio de bomba de succión de la Estación de Tránsito, Cota Cota y Villa Fátima, razón por la que, se muestran valores más altos que en gestiones pasadas
- Nota: Durante la gestión 2025 se cuenta también con los siguientes registros de 2 estaciones de monitoreo: Los Pinos (33µg/m3) y Garaje Municipal (22µg/m3)
- n.d.: No disponible
- µg/m3: Microgramos por metro cúbico
- OMS: Organización Mundial de la Salud
- RMCA: Reglamento en Materia de Contaminación Atmosférica

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c493-concentracion-en-promedio-anual-de-material-particulado-en-suspension/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=493&o=c`, API `GET cuadro/493`).
