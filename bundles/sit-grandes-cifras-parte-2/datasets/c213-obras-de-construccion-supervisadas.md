---
type: Dataset
title: OBRAS DE CONSTRUCCIÓN SUPERVISADAS
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: OBRAS DE CONSTRUCCIÓN SUPERVISADAS, 2010 - 2021 (p)
  ((En número de obras)). Fuente: Secretaría Municipal de Infraestructura Pública.'
resource: /nodes/c213-obras-de-construccion-supervisadas/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c213-obras-de-construccion-supervisadas/datapackage.yaml
  title: Contrato Frictionless Data Package de OBRAS DE CONSTRUCCIÓN SUPERVISADAS
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=213&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=213
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c213-obras-de-construccion-supervisadas/datapackage.yaml
    sha256: 0aca932e21645865e25c571c81c86d7515eba961d84d5614782a3f4471019fa2
  distributions:
  - path: /nodes/c213-obras-de-construccion-supervisadas/data.csv
    sha256: 648d630a6124d9523e791d344625a2ab00030a15b9d69e6d7223cb4393c3459d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# OBRAS DE CONSTRUCCIÓN SUPERVISADAS

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: OBRAS DE CONSTRUCCIÓN SUPERVISADAS, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `213` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública
- **Unidad de medida:** (En número de obras)
- **Última actualización SIT:** `2026-09-22T14:51:37.121Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c213-obras-de-construccion-supervisadas/datapackage.yaml) y [`data.csv`](../nodes/c213-obras-de-construccion-supervisadas/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Las cantidades del presente cuadro deben entenderse como un total, por lo que no se puede hacer una sumatoria general de cada agrupación, debido a que se podrían duplicar los valores
- (1) Obras Validadas exceptuando las Obras de Emergencia (OBE)
- (2) Obras con Modificación incluye: Contrato Modificatorio (CM), Orden de Cambio (OC)
- (3) Obras con Planillas de Pago incluyen: Planilla de Avance (PA), Planilla Única (PU), Planilla Final (PF)
- SGEO: Sistema de Gestión de Ejecución de Obras

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c213-obras-de-construccion-supervisadas/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=213&o=c`, API `GET cuadro/213`).
