---
type: Dataset
title: DISPOSICIÓN Y DESECHOS REALIZADOS SEGÚN TIPO DE ARTÍCULO DECOMISADO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DISPOSICIÓN Y DESECHOS REALIZADOS SEGÚN TIPO DE ARTÍCULO
  DECOMISADO, 2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Administración y Finanzas
  - Dirección de Administración General.'
resource: /nodes/c54-disposicion-y-desechos-realizados-segun-tipo-de-articulo-decomisado/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c54-disposicion-y-desechos-realizados-segun-tipo-de-articulo-decomisado/datapackage.yaml
  title: Contrato Frictionless Data Package de DISPOSICIÓN Y DESECHOS REALIZADOS SEGÚN TIPO DE ARTÍCULO
    DECOMISADO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=54&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=54
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c54-disposicion-y-desechos-realizados-segun-tipo-de-articulo-decomisado/datapackage.yaml
    sha256: 8812a7f13ddb7c1df1a7e4b30d22f0d6d12b7bf9affbad59f3d6d0efee6c4159
  distributions:
  - path: /nodes/c54-disposicion-y-desechos-realizados-segun-tipo-de-articulo-decomisado/data.csv
    sha256: 8f646693973db214f05bf31106a096481b7f7331adc9046ed802494d4d874737
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# DISPOSICIÓN Y DESECHOS REALIZADOS SEGÚN TIPO DE ARTÍCULO DECOMISADO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DISPOSICIÓN Y DESECHOS REALIZADOS SEGÚN TIPO DE ARTÍCULO DECOMISADO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `54` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Administración y Finanzas - Dirección de Administración General
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-09T19:45:51.557Z`
- **Registros extraídos:** 75 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c54-disposicion-y-desechos-realizados-segun-tipo-de-articulo-decomisado/datapackage.yaml) y [`data.csv`](../nodes/c54-disposicion-y-desechos-realizados-segun-tipo-de-articulo-decomisado/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Para la gestión 2019, las cantidades decomisadas bajaron priorizándose más bebidas. Por otro lado, se tuvo restricciones en el desecho de productos en el Relleno Sanitario por problemas existentes con el relleno
- (1) La cuarentena impuesta por la emergencia sanitaria por el COVID-19 existente en nuestro municipio , limitaron las gestiones para el desecho de objetos y productos decomisados

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c54-disposicion-y-desechos-realizados-segun-tipo-de-articulo-decomisado/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=54&o=c`, API `GET cuadro/54`).
