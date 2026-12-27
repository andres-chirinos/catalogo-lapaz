---
type: Dataset
title: PAGOS REALIZADOS POR ASEO URBANO SEGÚN EMPRESA OPERADORA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PAGOS REALIZADOS POR ASEO URBANO SEGÚN EMPRESA OPERADORA,
  2010 - 2021 (p) ((En bolivianos)). Fuente: Sistema de Regulación y Supervisión Municipal.'
resource: /nodes/c508-pagos-realizados-por-aseo-urbano-segun-empresa-operadora/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c508-pagos-realizados-por-aseo-urbano-segun-empresa-operadora/datapackage.yaml
  title: Contrato Frictionless Data Package de PAGOS REALIZADOS POR ASEO URBANO SEGÚN EMPRESA OPERADORA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=508&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=508
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c508-pagos-realizados-por-aseo-urbano-segun-empresa-operadora/datapackage.yaml
    sha256: d2a6784819b982d7899dd1d866db805ce9beaf2ed3400f4d99a0ea310d9855d5
  distributions:
  - path: /nodes/c508-pagos-realizados-por-aseo-urbano-segun-empresa-operadora/data.csv
    sha256: 19cb0ee2d4170f42d4016cc882396960056a0d473f621d90ddc291804108386c
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PAGOS REALIZADOS POR ASEO URBANO SEGÚN EMPRESA OPERADORA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PAGOS REALIZADOS POR ASEO URBANO SEGÚN EMPRESA OPERADORA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `508` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-05-21T17:52:00.096Z`
- **Registros extraídos:** 80 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c508-pagos-realizados-por-aseo-urbano-segun-empresa-operadora/datapackage.yaml) y [`data.csv`](../nodes/c508-pagos-realizados-por-aseo-urbano-segun-empresa-operadora/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) TERSA S.A. (LADERA ESTE), inicia operaciones el 12 de Julio de 2013, por contrato de excepción (un año), a partir de fecha 30/07/2014 inicia nuevo contrato N° GAMLP-2511/2014 suscrito con la empresa TERSA S.A. para el Servicio de Aseo Urbano en la Ladera Este y Servicio de Recolección y Transporte para el Área Rural (Hampaturi y Zongo Valle) del Municipio de La Paz, el cual tuvo una duración de 10 años y 63 días, periodo que culminó en fecha 1 de octubre del 2024
- (2) La Asociación Accidental "La Paz Limpia" inicia operaciones en noviembre de 2016
- (3) Se ajustaron los datos de TERSA S.A. Ladera Este y la Asociación Accidental "La Paz Limpia" para la gestión 2018
- (4) TREBOL S.A. (LADERA ESTE) inicio operaciones en el mes de octubre del 2024 con Contrato N° 1489/2024 suscrito con la empresa Tratamiento de Residuos de Bolivia (TREBOL S.A.)

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c508-pagos-realizados-por-aseo-urbano-segun-empresa-operadora/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=508&o=c`, API `GET cuadro/508`).
