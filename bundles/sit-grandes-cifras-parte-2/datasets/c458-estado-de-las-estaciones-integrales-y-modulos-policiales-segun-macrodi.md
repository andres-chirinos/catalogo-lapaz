---
type: Dataset
title: ESTADO DE LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTADO DE LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES
  SEGÚN MACRODISTRITO, 2010 - 2021 (p) ((En número de instalaciones policiales)). Fuente: Secretaría Municipal
  de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional.'
resource: /nodes/c458-estado-de-las-estaciones-integrales-y-modulos-policiales-segun-macrodi/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c458-estado-de-las-estaciones-integrales-y-modulos-policiales-segun-macrodi/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTADO DE LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES
    SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=458&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=458
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c458-estado-de-las-estaciones-integrales-y-modulos-policiales-segun-macrodi/datapackage.yaml
    sha256: b1fe9ee225211718aa3d193c715fb897bb24e7f8c74b77a43a45eed3f05d37f6
  distributions:
  - path: /nodes/c458-estado-de-las-estaciones-integrales-y-modulos-policiales-segun-macrodi/data.csv
    sha256: fd0e2849baa8616233b1b1700707f1b37960a56ad16e8c918dc55ddf65b4c2f8
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# ESTADO DE LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: ESTADO DE LAS ESTACIONES INTEGRALES Y MÓDULOS POLICIALES SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `458` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Movilidad y Seguridad Ciudadana - Dirección de Seguridad Ciudadana - Unidad de Prevención Situacional
- **Unidad de medida:** (En número de instalaciones policiales)
- **Última actualización SIT:** `2026-11-16T21:59:47.064Z`
- **Registros extraídos:** 512 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c458-estado-de-las-estaciones-integrales-y-modulos-policiales-segun-macrodi/datapackage.yaml) y [`data.csv`](../nodes/c458-estado-de-las-estaciones-integrales-y-modulos-policiales-segun-macrodi/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- (1) En la gestión 2016 se realizó la demolición del módulo policial Alonso de Mendoza a solicitud del SETRAM y SMIP
- (2) En la gestión 2017, se realizó la demolición del Módulo Policial Coro Coro por la construcción de una Sede Social
- (3) En la gestión 2018, en el Macrodistrito Centro fue demolido el Módulo Policial San Martín para la construcción del viaducto Plaza San Martín; el predio fue utilizado por los vecinos, por lo tanto ya no cuenta como módulo policial. El Módulo Policial Bolognia ya no funciona como módulo policial debido a que el predio está siendo utilizado por la UTOP
- (4) En la gestión 2019 en el mes de noviembre tras los conflictos sociales 12 infraestructuras policiales fueron siniestradas, de los cuales 7 dejaron de funcionar y son los siguientes: EPI Chasquipampa, Módulo Policial Rosales, Módulo Policial Achumani, Módulo Policial Litoral, Módulo Policial Zoológico, Módulo Policial Mallasilla y Módulo Policial Pampahasi
- (5) En la gestión 2021 No funcionaron por falta de personal, Módulo Policial Bella Vista, Módulo Policial Achumani calle 40, Módulo Policial Bajo Següencoma, Módulo Policial Bolognia, Módulo Policial Rosales, Módulo Policial Zoológico, Módulo Policial Mallasilla, Módulo Policial Pampahasi y Módulo Policial Las Lomas problemas en el sistema sanitario con el vecino
- (6) En la gestión 2022 los Módulos Policiales Litoral y Mallasilla no funcionaron por falta de personal policial

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c458-estado-de-las-estaciones-integrales-y-modulos-policiales-segun-macrodi/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=458&o=c`, API `GET cuadro/458`).
