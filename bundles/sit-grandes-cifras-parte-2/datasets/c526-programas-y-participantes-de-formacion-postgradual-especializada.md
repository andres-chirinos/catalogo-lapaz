---
type: Dataset
title: PROGRAMAS Y PARTICIPANTES DE FORMACIÓN POSTGRADUAL ESPECIALIZADA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROGRAMAS Y PARTICIPANTES DE FORMACIÓN POSTGRADUAL
  ESPECIALIZADA, 2010 - 2018 ((En número)). Fuente: Secretaría Ejecutiva Municipal - Dirección de Gestión
  de Recursos Humanos.'
resource: /nodes/c526-programas-y-participantes-de-formacion-postgradual-especializada/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c526-programas-y-participantes-de-formacion-postgradual-especializada/datapackage.yaml
  title: Contrato Frictionless Data Package de PROGRAMAS Y PARTICIPANTES DE FORMACIÓN POSTGRADUAL ESPECIALIZADA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=526&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=526
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c526-programas-y-participantes-de-formacion-postgradual-especializada/datapackage.yaml
    sha256: 3c042e4c726ebea450aec3380134ec09455a6b81cbe89337f49fd9c7ab3fb8c9
  distributions:
  - path: /nodes/c526-programas-y-participantes-de-formacion-postgradual-especializada/data.csv
    sha256: 5ed7a731d755b5fa8875d54d6665a00a68470eb762fe2969ead64d3b6dd4bd1d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2018-12-31'
---

# PROGRAMAS Y PARTICIPANTES DE FORMACIÓN POSTGRADUAL ESPECIALIZADA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PROGRAMAS Y PARTICIPANTES DE FORMACIÓN POSTGRADUAL ESPECIALIZADA, 2010 - 2018.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `526` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Ejecutiva Municipal - Dirección de Gestión de Recursos Humanos
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2023-03-23T14:13:26.491Z`
- **Registros extraídos:** 12 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c526-programas-y-participantes-de-formacion-postgradual-especializada/datapackage.yaml) y [`data.csv`](../nodes/c526-programas-y-participantes-de-formacion-postgradual-especializada/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: A partir de la gestión 2019, estos programas de formación postgradual dejaron de ejecutarse
- CCAM: Centro de Capacitación y Adiestramiento Municipal
- UCB: Universidad Católica Boliviana
- EMI: Escuela Militar de Ingeniería
- IPDRS: Instituto para el Desarrollo Rural de Sudamérica
- CIDES: Postgrado en Ciencias y Desarrollo
- UMSA: Universidad Mayor de San Andrés
- EGPP: Escuela de Gestión Pública Plurinacional
- CEPIES: Centro Psicopedagógico de Investigación en Educación Superior
- EpC: Escuela de Producción y Competitividad - UCB
- VIPFE: Viceministerio de Inversión Pública y Financiamiento Externo

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c526-programas-y-participantes-de-formacion-postgradual-especializada/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=526&o=c`, API `GET cuadro/526`).
