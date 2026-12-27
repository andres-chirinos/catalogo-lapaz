---
type: Dataset
title: CANTIDAD DE DENUNCIAS DE ROBO, VIOLENCIA, HECHOS DE TRANSITO y DELITOS CONTRA LA VIDA SEGÚN MACRODISTRITO
description: 'CANTIDAD DE DENUNCIAS DE ROBO, VIOLENCIA, HECHOS DE TRANSITO y DELITOS CONTRA LA VIDA SEGÚN
  MACRODISTRITO ((En número de denuncias)). Fuente: Comando Departamental de La Paz - Fuerza Especial
  de Lucha Contra el Crimen (FELCC) - Fuerza Especial de Lucha Contra la Violencia (FELCV).'
resource: /nodes/c608-cantidad-de-denuncias-de-robo-violencia-hechos-de-transito-y-delitos-c/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c608-cantidad-de-denuncias-de-robo-violencia-hechos-de-transito-y-delitos-c/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE DENUNCIAS DE ROBO, VIOLENCIA, HECHOS DE TRANSITO
    y DELITOS CONTRA LA VIDA SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=608&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=608
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c608-cantidad-de-denuncias-de-robo-violencia-hechos-de-transito-y-delitos-c/datapackage.yaml
    sha256: 906dbeee5473bbd297489870fe7dc34967983f3f5dc97b0831d0027e8cc5431d
  distributions:
  - path: /nodes/c608-cantidad-de-denuncias-de-robo-violencia-hechos-de-transito-y-delitos-c/data.csv
    sha256: 493c13f40d299a7f55b3c6bfded4876903fbb818575f7c00b32cdb3bece803e7
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2021-01-01'
      end: '2024-12-31'
---

# CANTIDAD DE DENUNCIAS DE ROBO, VIOLENCIA, HECHOS DE TRANSITO y DELITOS CONTRA LA VIDA SEGÚN MACRODISTRITO

CANTIDAD DE DENUNCIAS DE ROBO, VIOLENCIA, HECHOS DE TRANSITO y DELITOS CONTRA LA VIDA SEGÚN MACRODISTRITO.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `608` (Capítulo 4: Anexos)
- **Fuente institucional:** Comando Departamental de La Paz - Fuerza Especial de Lucha Contra el Crimen (FELCC) - Fuerza Especial de Lucha Contra la Violencia (FELCV)
- **Unidad de medida:** (En número de denuncias)
- **Última actualización SIT:** `2025-07-23T18:45:37.026Z`
- **Registros extraídos:** 92 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c608-cantidad-de-denuncias-de-robo-violencia-hechos-de-transito-y-delitos-c/datapackage.yaml) y [`data.csv`](../nodes/c608-cantidad-de-denuncias-de-robo-violencia-hechos-de-transito-y-delitos-c/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: En 2024 se ajustaron los datos para las gestiones 2021 y 2022 de acuerdo a información remitida por el Comando General de la Policía Boliviana
- Nota 2: En 2025 se ajustaron los datos de las gestión 2023 de acuerdo a información remitida por el Comando General de la Policía Boliviana
- (1) Hace referencia a: Violencia Familiar y/o Domestica
- (2) Hace referencia a: Choque, Colisión, Atropello, Otros hechos de transito, Encunetamiento, Caida, Vuelco, Embarracamiento, Deslizamiento, Atricción, Sumersión
- (3) Hace referencia a: feminicidio, homicidio, asesinato, infanticidio o parridicio
- (4) Para 2021, adicionalmente a los datos del cuadro, no se encuentra identificado el distrito de ocurrencia de: 14 denuncias de robo, 41 denuncias de violencia y 47 hechos de accidentes de tránsito
- (5) Para 2022, adicionalmente a los datos del cuadro, no se encuentra identificado el distrito de ocurrencia de: 27 denuncias de robo, 40 denuncias de violencia, 60 hechos de accidentes de tránsito y 1 delito contra la vida

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c608-cantidad-de-denuncias-de-robo-violencia-hechos-de-transito-y-delitos-c/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=608&o=c`, API `GET cuadro/608`).
