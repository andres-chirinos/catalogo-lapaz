---
type: Dataset
title: IMPORTE DE PRELIQUIDACIONES DE PAGOS EFECTUADOS A EMPRESAS PROVEEDORAS DEL ALIMENTO COMPLEMENTARIO
  ESCOLAR
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: IMPORTE DE PRELIQUIDACIONES DE PAGOS EFECTUADOS A
  EMPRESAS PROVEEDORAS DEL ALIMENTO COMPLEMENTARIO ESCOLAR, 2010 - 2021 (p) ((En bolivianos)). Fuente:
  Sistema de Regulación y Supervisión Municipal.'
resource: /nodes/c519-importe-de-preliquidaciones-de-pagos-efectuados-a-empresas-proveedoras/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c519-importe-de-preliquidaciones-de-pagos-efectuados-a-empresas-proveedoras/datapackage.yaml
  title: Contrato Frictionless Data Package de IMPORTE DE PRELIQUIDACIONES DE PAGOS EFECTUADOS A EMPRESAS
    PROVEEDORAS DEL ALIMENTO COMPLEMENTARIO ESCOLAR
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=519&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=519
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c519-importe-de-preliquidaciones-de-pagos-efectuados-a-empresas-proveedoras/datapackage.yaml
    sha256: f1e0c28bb963f73006f3f3f246603ec8935fcdbe829949c57985866bfa055e01
  distributions:
  - path: /nodes/c519-importe-de-preliquidaciones-de-pagos-efectuados-a-empresas-proveedoras/data.csv
    sha256: ac6c1890205523d79c3cdb50310e97df0389f6e1cae7ec93c90d8cb017d4c123
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# IMPORTE DE PRELIQUIDACIONES DE PAGOS EFECTUADOS A EMPRESAS PROVEEDORAS DEL ALIMENTO COMPLEMENTARIO ESCOLAR

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: IMPORTE DE PRELIQUIDACIONES DE PAGOS EFECTUADOS A EMPRESAS PROVEEDORAS DEL ALIMENTO COMPLEMENTARIO ESCOLAR, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `519` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-10-14T21:17:05.659Z`
- **Registros extraídos:** 368 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c519-importe-de-preliquidaciones-de-pagos-efectuados-a-empresas-proveedoras/datapackage.yaml) y [`data.csv`](../nodes/c519-importe-de-preliquidaciones-de-pagos-efectuados-a-empresas-proveedoras/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La empresa LACTEOSBOL inicio la entrega en el segundo periodo de la gestión 2015
- Nota 2: Para las gestiones 2017-2018, únicamente se suscribió contrato con la Empresa Pública Productiva Lácteos de Bolivia, para la provisión del alimento complementario escolar
- Nota 3: Para las gestiones 2019-2020, únicamente se suscribió contrato con Empresa Boliviana de Alimentos y Derivados (EBA), para la provisión del Alimento Complementario Escolar
- Nota 4: Debido a la pandemia por el COVID-19 en la gestión 2021 no se generó ningún contrato para la provisión de Alimento Complementario Escolar
- Nota 5: Para la gestión 2022, se firman los siguientes contratos: Asociación Accidental Vida Sana La Paz conformada por EBA, Compañía de Alimentos y SOALPRO; Asociación Accidental Collita Nutritiva, conformada por TECALIM, SIMSA y SOALPRO; y la Asociación Accidental Frutimiel conformada por Bolivia Vende, Roberto Palma Mullisaca y APICRUZ
- (1) En la gestión 2019 existieron conflictos sociales (bloqueos, paros y conflictos sociales a nivel nacional que impidió la entrega del Alimento Complementario Escolar), además de la implementación de la ración Única (1 solo componente de mayor volumen)
- (2) En la gestión 2020 no se ejecutó en su totalidad la entrega del ACE debido a la pandemia a nivel mundial COVID-19, (entrega efectuada hasta fecha 12 de marzo), por lo mencionado la suspensión de entrega del ACE, fue hasta finales de la gestión 2020 sin retorno a clases presenciales
- (3) En abril de la gestión 2023 la empresa Compañía de Alimentos se retira de la Asociación por lo que la empresa SOALPRO asume todas las responsabilidades
- ACE: Alimento Complementario Escolar
- COMPAÑÍA DE ALIMENTOS: Compañía de Alimentos (DELIZIA)
- ILPAZ: Industria de Lácteos La Paz
- SOALPRO: Sociedad de Alimentos Procesados
- SICLAF: Sociedad Industrial Comercial 'La Francesa'
- TECALIM: Tecnología en Alimentos
- SIMSA: Sociedad Industrial Molinera S.A.
- UNAPO: Unión Asociación de Productores Orgánicos
- LACTEOSBOL: Empresa Pública Productiva Lácteos de Bolivia
- EBA: Empresa Boliviana de Alimentos y Derivados

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c519-importe-de-preliquidaciones-de-pagos-efectuados-a-empresas-proveedoras/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=519&o=c`, API `GET cuadro/519`).
