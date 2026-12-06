---
type: Dataset
title: CANTIDAD DE RACIONES SÓLIDAS Y LÍQUIDAS DEL ALIMENTO COMPLEMENTARIO ESCOLAR DISTRIBUIDAS POR EMPRESA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE RACIONES SÓLIDAS Y LÍQUIDAS DEL ALIMENTO
  COMPLEMENTARIO ESCOLAR DISTRIBUIDAS POR EMPRESA, 2010 (1)- 2021 (p) (5) ((En unidades)). Fuente: Sistema
  de Regulación y Supervisión Municipal.'
resource: /nodes/c514-cantidad-de-raciones-solidas-y-liquidas-del-alimento-complementario-es/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c514-cantidad-de-raciones-solidas-y-liquidas-del-alimento-complementario-es/datapackage.yaml
  title: Contrato Frictionless Data Package de CANTIDAD DE RACIONES SÓLIDAS Y LÍQUIDAS DEL ALIMENTO COMPLEMENTARIO
    ESCOLAR DISTRIBUIDAS POR EMPRESA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=514&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=514
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c514-cantidad-de-raciones-solidas-y-liquidas-del-alimento-complementario-es/datapackage.yaml
    sha256: 50f7dae98d0ab72dfcfee32d9710d1ff3db88f5924b7c91ed4566e4a1387a01d
  distributions:
  - path: /nodes/c514-cantidad-de-raciones-solidas-y-liquidas-del-alimento-complementario-es/data.csv
    sha256: f7a25a69df9acf19146ed0a5b9c4508593ebf1fd4305b442b7b52286f4e50b0d
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# CANTIDAD DE RACIONES SÓLIDAS Y LÍQUIDAS DEL ALIMENTO COMPLEMENTARIO ESCOLAR DISTRIBUIDAS POR EMPRESA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: CANTIDAD DE RACIONES SÓLIDAS Y LÍQUIDAS DEL ALIMENTO COMPLEMENTARIO ESCOLAR DISTRIBUIDAS POR EMPRESA, 2010 (1)- 2021 (p) (5).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `514` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En unidades)
- **Última actualización SIT:** `2026-10-14T21:29:08.008Z`
- **Registros extraídos:** 352 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c514-cantidad-de-raciones-solidas-y-liquidas-del-alimento-complementario-es/datapackage.yaml) y [`data.csv`](../nodes/c514-cantidad-de-raciones-solidas-y-liquidas-del-alimento-complementario-es/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Las empresas PAN CRIS e ILPAZ no fueron proveedoras del alimento complementario escolar en las gestiones 2013 y 2014. Asimismo, se aclara que no se firmó contrato en las gestiones 2013 y 2014 con la empresa "EL PAN CASERO", por lo que, esta viene a ser una sub proveedora y no proveedora
- Nota 2: Se considera proveedora, a la empresa que tiene contrato suscrito con el Gobierno Autónomo Municipal de La Paz
- Nota 3: Se considera sub proveedora, a la empresa que tiene contrato suscrito con la alguna de las proveedoras; mismas que subcontratan el servicio de producción y distribución de diferentes tipos de raciones
- Nota 4: Para las gestiones 2017-2018, únicamente se suscribió contrato con Empresa Publica Productiva Lácteos de Bolivia, para la provisión del alimento complementario escolar
- Nota 5: Para las gestiones 2019-2020, únicamente se suscribió contrato con Empresa Boliviana de Alimentos y Derivados (EBA), para la provisión del alimento complementario escolar
- Nota 6: En la gestión 2022 se firmaron los siguientes contratos: Asociación accidental Vida Sana La Paz: conformada por las empresas EBA, Compañía de Alimentos y SOALPRO; Asociación accidental Collita Nutritiva: conformada por TECALIM, SIMSA y SOALPRO; Asociación accidental: conformada por Bolivia Vende, Roberto Palma Mullisaca y APICRUZ
- (1) El año 2010 se destinó una empresa a cada Macrodistrito
- (2) Los contratos con las empresas Pan Casero, ILPAZ y Pan Cris tuvieron vigencia las gestiones 2010 - 2011
- (3) En la gestión 2019 existieron conflictos sociales (bloqueos, paros y conflictos sociales a nivel nacional que impidió la entrega del Alimento Complementario Escolar), además de la implementación de la ración Única (1 solo componente de mayor volumen)
- (4) En la gestión 2020 no se ejecutó en su totalidad la entrega del ACE debido a la pandemia a nivel mundial COVID-19, (entrega efectuada hasta fecha 12 de marzo), por lo mencionado la suspensión de entrega del ACE, fue hasta finales de la gestión 2020 sin retorno a clases presenciales
- (5) En la gestión 2021, debido a la Pandemia por el COVID-19, no se contrató a ninguna empresa para la provisión de Alimento Complementario Escolar
- (6) En abril de la gestión 2023 la empresa Compañía de Alimentos se retira de la Asociación por lo que la empresa SOALPRO asume todas las responsabilidades
- COMPAÑÍA DE ALIMENTOS: Compañía de Alimentos (DELIZIA)
- ILPAZ: Industria de Lácteos La Paz
- SOALPRO: Sociedad de Alimentos Procesados
- SICLAF: Sociedad Industrial Comercial "La Francesa"
- TECALIM: Tecnología en Alimentos
- SIMSA: Sociedad Industrial Molinera S.A.
- UNAPO: Unión Asociación de Productores Orgánicos
- LACTEOSBOL: Empresas Públicas Productivas Lácteos de Bolivia
- EBA: Empresa Boliviana de Alimentos y Derivados

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c514-cantidad-de-raciones-solidas-y-liquidas-del-alimento-complementario-es/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=514&o=c`, API `GET cuadro/514`).
