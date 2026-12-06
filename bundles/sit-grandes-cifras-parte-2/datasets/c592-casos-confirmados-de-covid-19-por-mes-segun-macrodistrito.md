---
type: Dataset
title: CASOS CONFIRMADOS DE COVID-19 POR MES SEGÚN MACRODISTRITO
description: 'MUNICIPIO DE LA PAZ: CASOS CONFIRMADOS DE COVID-19 POR MES SEGÚN MACRODISTRITO, 2020 y 2022
  (p) ((En número)). Fuente: Servicio Departamental de Salud de La Paz.'
resource: /nodes/c592-casos-confirmados-de-covid-19-por-mes-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c592-casos-confirmados-de-covid-19-por-mes-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de CASOS CONFIRMADOS DE COVID-19 POR MES SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=592&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=592
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c592-casos-confirmados-de-covid-19-por-mes-segun-macrodistrito/datapackage.yaml
    sha256: 26d36a1517d267b05a47b242fd8124c77c292d125df09392363101f5353b698d
  distributions:
  - path: /nodes/c592-casos-confirmados-de-covid-19-por-mes-segun-macrodistrito/data.csv
    sha256: 434faabb3e269582f1442d9538d102ab730feb35cfd7ffa81db4056605c94feb
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2020-01-01'
      end: '2022-12-31'
---

# CASOS CONFIRMADOS DE COVID-19 POR MES SEGÚN MACRODISTRITO

MUNICIPIO DE LA PAZ: CASOS CONFIRMADOS DE COVID-19 POR MES SEGÚN MACRODISTRITO, 2020 y 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `592` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Servicio Departamental de Salud de La Paz
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2025-05-30T16:18:41.073Z`
- **Registros extraídos:** 34 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c592-casos-confirmados-de-covid-19-por-mes-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c592-casos-confirmados-de-covid-19-por-mes-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: A partir del año 2022 la tasa de letalidad alcanzo niveles cercanos a 0,0% como resultado de las medidas de inmunización. En este sentido, Zongo y Hampaturi no presenta contagios en varios meses
- Nota 2: A partir del año 2023 la información presentada en este cuadro dejó de actualizarse tras la declaración del fin de la emergencia sanitaria y el descenso de los casos de COVID-19 en el Municipio de La Paz.
- (1) Los casos confirmados sin dirección pertenecen a aquellos pacientes positivos que brindaron información errónea de su dirección o no registraron la misma, razón por la que no fue posible georreferenciar el caso
- na.: Sin información

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c592-casos-confirmados-de-covid-19-por-mes-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=592&o=c`, API `GET cuadro/592`).
