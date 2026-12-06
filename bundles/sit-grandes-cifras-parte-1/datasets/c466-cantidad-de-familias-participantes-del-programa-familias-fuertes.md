---
type: Dataset
title: CANTIDAD DE FAMILIAS PARTICIPANTES DEL PROGRAMA FAMILIAS FUERTES
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE FAMILIAS PARTICIPANTES DEL PROGRAMA FAMILIAS
  FUERTES, 2016 - 2021 (p) ((En cantidad de familias)). Fuente: Secretaría Municipal de Movilidad y Seguridad
  Ciudadana - Dirección de Seguridad Ciudadana.'
resource: /nodes/c466-cantidad-de-familias-participantes-del-programa-familias-fuertes/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c466-cantidad-de-familias-participantes-del-programa-familias-fuertes/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE FAMILIAS PARTICIPANTES DEL PROGRAMA FAMILIAS
    FUERTES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=466&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=466
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c466-cantidad-de-familias-participantes-del-programa-familias-fuertes/datapackage.yaml
    sha256: c181cffd69506c44cf3e4f934ba57ffe76f90615e188b7700a38402c21ed9d44
  distributions:
  - path: /nodes/c466-cantidad-de-familias-participantes-del-programa-familias-fuertes/data.csv
    sha256: 10db9b0d341e44ed25debb6e98c014396c275e645bfeabbc9c837df933bcdb89
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2016-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE FAMILIAS PARTICIPANTES DEL PROGRAMA FAMILIAS FUERTES

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE FAMILIAS PARTICIPANTES DEL PROGRAMA FAMILIAS FUERTES, 2016 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `466` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana
- **Unidad de medida:** (En cantidad de familias)
- **Última actualización SIT:** `2026-09-22T13:34:25.887Z`
- **Registros extraídos:** 49 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c466-cantidad-de-familias-participantes-del-programa-familias-fuertes/datapackage.yaml) y [`data.csv`](../nodes/c466-cantidad-de-familias-participantes-del-programa-familias-fuertes/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Por efectos de la pandemia en la gestión 2020 y 2021 no se realizó el programa familias fuertes
- (1) En la gestión 2023, se capacitó a través de la Oficina de las Naciones Unidas contra la Droga y el Delito (UNODC) y de la Dirección de Seguridad Ciudadana, en la Metodología del Programa Construyendo Familias
- (2) El programa de Familias fuertes no se ejecutó en la gestión 2024 el mismo está desactualizado y la UNODC lo cambió por el programa Construyendo Familias, y está diseñado para ayudar a las familias de bajos recursos a manejar los retos asociados a su condición, apreciando sus fortalezas que han desarrollado para manejar sus dificultades y construir nuevas habilidades para lidiar con el estrés diario. Este nuevo programa será implementado una vez se capacite al número de personas que el programa requiere
- (3) En la gestión 2025, el programa Construyendo Familias no se implementó por falta de la cantidad mínima de personas que el programa requiere

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c466-cantidad-de-familias-participantes-del-programa-familias-fuertes/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=466&o=c`, API `GET cuadro/466`).
