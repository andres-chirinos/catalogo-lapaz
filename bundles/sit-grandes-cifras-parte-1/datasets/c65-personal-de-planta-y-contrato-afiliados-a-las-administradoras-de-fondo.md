---
type: Dataset
title: PERSONAL DE PLANTA Y CONTRATO AFILIADOS A LAS ADMINISTRADORAS DE FONDO DE PENSIONES SEGÚN SEXO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAL DE PLANTA Y CONTRATO AFILIADOS A LAS ADMINISTRADORAS
  DE FONDO DE PENSIONES SEGÚN SEXO, 2010 - 2021 (p) ((En número de personas)). Fuente: Secretaria Municipal
  de Administración y Finanzas - Dirección de Gestión de Recursos Humanos.'
resource: /nodes/c65-personal-de-planta-y-contrato-afiliados-a-las-administradoras-de-fondo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c65-personal-de-planta-y-contrato-afiliados-a-las-administradoras-de-fondo/datapackage.yaml
  title: Contrato Frictionless Data Package de PERSONAL DE PLANTA Y CONTRATO AFILIADOS A LAS ADMINISTRADORAS
    DE FONDO DE PENSIONES SEGÚN SEXO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=65&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=65
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c65-personal-de-planta-y-contrato-afiliados-a-las-administradoras-de-fondo/datapackage.yaml
    sha256: be469eb7bfd9923623f8fe09f0653387195bbc004d37c2be0b1b8cf992b0c7be
  distributions:
  - path: /nodes/c65-personal-de-planta-y-contrato-afiliados-a-las-administradoras-de-fondo/data.csv
    sha256: 7c3efd56242fe8d2d31e59d59ee2c7216505864eedaca28773850c401daefe72
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PERSONAL DE PLANTA Y CONTRATO AFILIADOS A LAS ADMINISTRADORAS DE FONDO DE PENSIONES SEGÚN SEXO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PERSONAL DE PLANTA Y CONTRATO AFILIADOS A LAS ADMINISTRADORAS DE FONDO DE PENSIONES SEGÚN SEXO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `65` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaria Municipal de Administración y Finanzas - Dirección de Gestión de Recursos Humanos
- **Unidad de medida:** (En número de personas)
- **Última actualización SIT:** `2026-10-21T23:30:06.288Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c65-personal-de-planta-y-contrato-afiliados-a-las-administradoras-de-fondo/datapackage.yaml) y [`data.csv`](../nodes/c65-personal-de-planta-y-contrato-afiliados-a-las-administradoras-de-fondo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La Gestora Pública de la Seguridad Social de Largo Plazo inicia sus actividades de forma parcial a partir de 2022, dicho inicio se encuentra amparado en el Decreto Supremo Nº 4585 de 15 de septiembre de 2021

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c65-personal-de-planta-y-contrato-afiliados-a-las-administradoras-de-fondo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=65&o=c`, API `GET cuadro/65`).
