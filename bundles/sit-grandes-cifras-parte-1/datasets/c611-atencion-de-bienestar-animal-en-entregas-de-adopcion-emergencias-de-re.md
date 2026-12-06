---
type: Dataset
title: ATENCIÓN DE BIENESTAR ANIMAL EN ENTREGAS DE ADOPCIÓN, EMERGENCIAS DE RESCATE DE CANES Y REGISTRO
  DE CARNETIZACIÓN DE MASCOTA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ATENCIÓN DE BIENESTAR ANIMAL, 2015-2022 (p) ((En
  número)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad
  de Atención Integral de Animales y Zoonosis.'
resource: /nodes/c611-atencion-de-bienestar-animal-en-entregas-de-adopcion-emergencias-de-re/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c611-atencion-de-bienestar-animal-en-entregas-de-adopcion-emergencias-de-re/datapackage.yaml
  title: Contrato Frictionless Data Package de ATENCIÓN DE BIENESTAR ANIMAL EN ENTREGAS DE ADOPCIÓN, EMERGENCIAS
    DE RESCATE DE CANES Y REGISTRO DE CARNETIZACIÓN DE MASCOTA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=611&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=611
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c611-atencion-de-bienestar-animal-en-entregas-de-adopcion-emergencias-de-re/datapackage.yaml
    sha256: 94b9ff67fd6ebe099a13ea878d34f798b7e2fd11c52aed69fca07262917f3911
  distributions:
  - path: /nodes/c611-atencion-de-bienestar-animal-en-entregas-de-adopcion-emergencias-de-re/data.csv
    sha256: 166d993d98d2d2c61b18f33cea8ac81f4bbe1382f6c6132bbb106bf402eddeb8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2015-01-01'
      end: '2025-12-31'
---

# ATENCIÓN DE BIENESTAR ANIMAL EN ENTREGAS DE ADOPCIÓN, EMERGENCIAS DE RESCATE DE CANES Y REGISTRO DE CARNETIZACIÓN DE MASCOTA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ATENCIÓN DE BIENESTAR ANIMAL, 2015-2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `611` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Atención Integral de Animales y Zoonosis
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T16:10:09.047Z`
- **Registros extraídos:** 110 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c611-atencion-de-bienestar-animal-en-entregas-de-adopcion-emergencias-de-re/datapackage.yaml) y [`data.csv`](../nodes/c611-atencion-de-bienestar-animal-en-entregas-de-adopcion-emergencias-de-re/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Para la gestión 2023, se realizó la campaña continua de registro y carnetización mediante el monitoreo de la Unidad de Salud Integral de Animales y Zoonosis
- (1) En cumplimiento a normativa municipal vigente Ley Municipal Autonómica G.A.M.L.P. Nº 239 la que precautela el bienestar de los animales de compañía y la Salud Publica en el Muncipio de La Paz, y la asignación de nuevas competencias a la Unidad de Salud Integral de Animales y Zoonosis en materia de Bienestar Animal
- (2) La Norma Nacional de Profilaxis para Rabia Humana y Animales Domésticos de 2012 indica que los Centros Municipales de Zoonosis deben garantizar el control y prevención de las enfermedades zoonóticas "rabia" y dar cumplimiento a la Norma antes mencionada

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c611-atencion-de-bienestar-animal-en-entregas-de-adopcion-emergencias-de-re/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=611&o=c`, API `GET cuadro/611`).
