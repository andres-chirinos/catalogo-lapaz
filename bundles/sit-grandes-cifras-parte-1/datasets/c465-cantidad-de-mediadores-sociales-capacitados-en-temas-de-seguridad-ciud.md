---
type: Dataset
title: CANTIDAD DE MEDIADORES SOCIALES CAPACITADOS EN TEMAS DE SEGURIDAD CIUDADANA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE MEDIADORES SOCIALES CAPACITADOS EN TEMAS
  DE SEGURIDAD CIUDADANA, 2011 - 2021 (p) ((En cantidad de participantes)). Fuente: Secretaría Municipal
  de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención y Protección
  Social.'
resource: /nodes/c465-cantidad-de-mediadores-sociales-capacitados-en-temas-de-seguridad-ciud/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c465-cantidad-de-mediadores-sociales-capacitados-en-temas-de-seguridad-ciud/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE MEDIADORES SOCIALES CAPACITADOS EN TEMAS DE
    SEGURIDAD CIUDADANA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=465&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=465
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c465-cantidad-de-mediadores-sociales-capacitados-en-temas-de-seguridad-ciud/datapackage.yaml
    sha256: 9eda5beb5ace77ccc283c9574324969a5b30166ed30599d13035bcd556869aeb
  distributions:
  - path: /nodes/c465-cantidad-de-mediadores-sociales-capacitados-en-temas-de-seguridad-ciud/data.csv
    sha256: d2b77b7c4f182de17a005cabe1d36d2e48aa0bce62886ef92292cd2ccb5d4480
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE MEDIADORES SOCIALES CAPACITADOS EN TEMAS DE SEGURIDAD CIUDADANA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE MEDIADORES SOCIALES CAPACITADOS EN TEMAS DE SEGURIDAD CIUDADANA, 2011 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `465` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención y Protección Social
- **Unidad de medida:** (En cantidad de participantes)
- **Última actualización SIT:** `2026-09-29T22:09:20.426Z`
- **Registros extraídos:** 105 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c465-cantidad-de-mediadores-sociales-capacitados-en-temas-de-seguridad-ciud/datapackage.yaml) y [`data.csv`](../nodes/c465-cantidad-de-mediadores-sociales-capacitados-en-temas-de-seguridad-ciud/data.csv).[^contrato-dp]

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c465-cantidad-de-mediadores-sociales-capacitados-en-temas-de-seguridad-ciud/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=465&o=c`, API `GET cuadro/465`).
