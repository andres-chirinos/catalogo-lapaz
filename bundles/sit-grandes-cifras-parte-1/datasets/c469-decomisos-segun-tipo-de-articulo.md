---
type: Dataset
title: DECOMISOS SEGÚN TIPO DE ARTÍCULO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DECOMISOS SEGÚN TIPO DE ARTÍCULO, 2010 - 2021 (p)
  ((En número)). Fuente: Despacho Alcalde Municipal - Intendencia Municipal.'
resource: /nodes/c469-decomisos-segun-tipo-de-articulo/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c469-decomisos-segun-tipo-de-articulo/datapackage.yaml
  title: Contrato Frictionless Data Package de DECOMISOS SEGÚN TIPO DE ARTÍCULO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=469&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=469
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c469-decomisos-segun-tipo-de-articulo/datapackage.yaml
    sha256: 8df5c197080a49562f76cc723938075f3f6074d651e72de149be8461a3022244
  distributions:
  - path: /nodes/c469-decomisos-segun-tipo-de-articulo/data.csv
    sha256: ddd032ae1649f0cdb2c6e0c4902f683e445952f08fd66e4618d229f3d8fbfbcf
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# DECOMISOS SEGÚN TIPO DE ARTÍCULO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: DECOMISOS SEGÚN TIPO DE ARTÍCULO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `469` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Despacho Alcalde Municipal - Intendencia Municipal
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-09-07T20:48:49.846Z`
- **Registros extraídos:** 160 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c469-decomisos-segun-tipo-de-articulo/datapackage.yaml) y [`data.csv`](../nodes/c469-decomisos-segun-tipo-de-articulo/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: El cuadro de decomisos efectuados no tendrá pertinencia con las destrucciones realizadas, debido a que las destrucciones muchas veces contemplan restantes de la gestión anterior que no fueron destruidas
- Nota 2: En la gestión 2019 se añade la actividad "alimentos contaminados en mal estado en Kg", la cual se realizaba desde la gestión 2012, actualizando dicha información desde esa gestión
- Nota 3: Desde la gestión 2016 la Intendencia Municipal deja de realizar operativos en conjunto con la Guardia Municipal pasando a ser parte administrativa y fiscalizadora de actividades económicas
- (1) Hasta la gestión 2012 la Unidad de Guardia Municipal dependía de la Dirección de Gobernabilidad
- (2) En la gestión 2024 la Intendencia Municipal pasa a depender de las Subalcaldías, convirtiéndose de esta manera en Intendencia Municipal Macrodistrital
- (3) A partir de la gestión 2025 por Decreto Municipal Nro. 14/2025 de fecha 18/06/2025, las siete unidades de Intendencias Macrodistritales pasan a depender de la Dirección Municipal de Gobernabilidad y a habilitarse una Intendencia Municipal
- sd: Sin datos
- SENASAG: Servicio Nacional de Sanidad Agropecuaria e Inocuidad Alimentaria
- Kg: Kilogramos

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c469-decomisos-segun-tipo-de-articulo/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=469&o=c`, API `GET cuadro/469`).
