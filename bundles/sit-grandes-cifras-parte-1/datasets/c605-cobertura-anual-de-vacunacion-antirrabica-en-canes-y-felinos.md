---
type: Dataset
title: COBERTURA ANUAL DE VACUNACION ANTIRRABICA EN CANES Y FELINOS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COBERTURA DE LA VACUNACION ANTIRRABICA ANUAL, 2010-2022
  (p) ((En número)). Fuente: Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral
  -Unidad de Atención Integral de Animales y Zoonosis.'
resource: /nodes/c605-cobertura-anual-de-vacunacion-antirrabica-en-canes-y-felinos/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c605-cobertura-anual-de-vacunacion-antirrabica-en-canes-y-felinos/datapackage.yaml
  title: Contrato Frictionless Data Package de COBERTURA ANUAL DE VACUNACION ANTIRRABICA EN CANES Y FELINOS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=605&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=605
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c605-cobertura-anual-de-vacunacion-antirrabica-en-canes-y-felinos/datapackage.yaml
    sha256: 9d73227aee2feb9274c112ae5c719e54c2082b3d4bbd29ee3f8457c99c131ad6
  distributions:
  - path: /nodes/c605-cobertura-anual-de-vacunacion-antirrabica-en-canes-y-felinos/data.csv
    sha256: bad1a9e3c46bc251f360be89c6968a4e036286ff6c390a753aa054ad892edc13
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# COBERTURA ANUAL DE VACUNACION ANTIRRABICA EN CANES Y FELINOS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: COBERTURA DE LA VACUNACION ANTIRRABICA ANUAL, 2010-2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `605` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Desarrollo Humano -Dirección de Atención Social Integral -Unidad de Atención Integral de Animales y Zoonosis
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-10T15:47:52.749Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c605-cobertura-anual-de-vacunacion-antirrabica-en-canes-y-felinos/datapackage.yaml) y [`data.csv`](../nodes/c605-cobertura-anual-de-vacunacion-antirrabica-en-canes-y-felinos/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Las campañas de Vacunación antirrábica se realiza de forma anual en cumplimiento a norma nacional de profilaxis para rabia humana y animales domésticos, dicha actividad es organizada por el Sedes y coadyuvada por el GAMLP a través de la Secretaria Municipal de Salud y Deportes - Unidad de Salud Integral de Animales y Zoonosis

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c605-cobertura-anual-de-vacunacion-antirrabica-en-canes-y-felinos/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=605&o=c`, API `GET cuadro/605`).
