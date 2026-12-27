---
type: Dataset
title: IMPORTE CORRESPONDIENTE A PENALIDADES EJECUTADAS POR EMPRESA
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: IMPORTE CORRESPONDIENTE A PENALIDADES EJECUTADAS
  POR EMPRESA, 2010 - 2021 (p) ((En bolivianos)). Fuente: Sistema de Regulación y Supervisión Municipal.'
resource: /nodes/c517-importe-correspondiente-a-penalidades-ejecutadas-por-empresa/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c517-importe-correspondiente-a-penalidades-ejecutadas-por-empresa/datapackage.yaml
  title: Contrato Frictionless Data Package de IMPORTE CORRESPONDIENTE A PENALIDADES EJECUTADAS POR EMPRESA
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=517&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=517
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c517-importe-correspondiente-a-penalidades-ejecutadas-por-empresa/datapackage.yaml
    sha256: 726f88f24d84cb420efeebc1a05ecc45f60ad79a1b89febc0bbc8882764b075f
  distributions:
  - path: /nodes/c517-importe-correspondiente-a-penalidades-ejecutadas-por-empresa/data.csv
    sha256: 5997aa7d35a201fb72bb31a48cc7cae33f4f848836a40965aae5fd75e846b07b
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# IMPORTE CORRESPONDIENTE A PENALIDADES EJECUTADAS POR EMPRESA

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: IMPORTE CORRESPONDIENTE A PENALIDADES EJECUTADAS POR EMPRESA, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `517` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Sistema de Regulación y Supervisión Municipal
- **Unidad de medida:** (En bolivianos)
- **Última actualización SIT:** `2026-10-14T21:23:01.705Z`
- **Registros extraídos:** 304 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c517-importe-correspondiente-a-penalidades-ejecutadas-por-empresa/datapackage.yaml) y [`data.csv`](../nodes/c517-importe-correspondiente-a-penalidades-ejecutadas-por-empresa/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: Las empresas PAN CRIS e ILPAZ no fueron proveedoras del alimento complementario escolar en las gestiones 2013 y 2014. Asimismo, se aclara que no se firmó contrato en las gestiones 2013 y 2014 con la empresa "EL PAN CASERO", por lo que ésta viene a ser una sub proveedora y no proveedora
- Nota 2: La información para la gestión 2017 no considera procedimientos administrativos sancionatorios que no alcanzaron su conclusión
- Nota 3: El monto de las penalidades de LACTEOSOL corresponde a las penalidades que fueron ejecutadas y monetizadas durante la gestión 2018, de este monto Bs.-173,280,00 corresponden a penalidades de las gestiones 2017 y Bs.- 137,180,00 corresponden a penalidades de la gestión 2018 . Quedan pendientes de ejecución y monetización penalidades de la gestión 2018, mismas que concluirán su proceso sancionatorio durante la gestión 2019
- Nota 4: El monto de las penalidades de LACTEOSOL corresponde a las penalidades que fueron ejecutadas y monetizadas durante la gestión 2019, correspondientes a las penalidades de la gestión 2018 el monto es Bs.-272.555,00
- Nota 5: El monto de las penalidades de EBA corresponde a las penalidades que fueron ejecutadas y monetizadas durante la gestión 2019, monto Bs.-63.860,00 corresponden a penalidades de las gestiones 2019, quedan pendientes de ejecucion y monetización penalidades de la gestión 2019, mismas que concluirán su proceso sancionatorio durante la gestión 2020
- Nota 6: El monto de las penalidades de EBA corresponde a las penalidades que fueron ejecutadas y monetizadas durante la gestión 2020, de este monto Bs.-197.760,00 corresponden a penalidades de las gestiones 2019, quedando sin pendiente ningún proceso sancionatorio, asimismo se aclara que en la gestión 2020 no se tuvo ninguna penalidad
- Nota 7: En la gestión 2020 no se ejecutó en su totalidad la entrega del ACE debido a la pandemia a nivel mundial COVID-19, (entrega efectuada hasta fecha 12 de marzo), suspensión definitiva de clases presenciales hasta finales de la gestión 2020
- Nota 8: En la gestión 2021, debido a la pandemia por el COVID-19 no se generó ningún contrato para la provisión de Alimento Complementario Escolar

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c517-importe-correspondiente-a-penalidades-ejecutadas-por-empresa/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=517&o=c`, API `GET cuadro/517`).
