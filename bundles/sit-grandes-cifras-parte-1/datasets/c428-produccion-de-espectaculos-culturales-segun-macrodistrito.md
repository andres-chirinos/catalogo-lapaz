---
type: Dataset
title: PRODUCCIÓN DE ESPECTÁCULOS CULTURALES SEGÚN MACRODISTRITO
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRODUCCIÓN DE ESPECTÁCULOS CULTURALES SEGÚN MACRODISTRITO,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Culturas - Dirección de Promoción de
  la Diversidad Cultural y Patrimonio Inmaterial.'
resource: /nodes/c428-produccion-de-espectaculos-culturales-segun-macrodistrito/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c428-produccion-de-espectaculos-culturales-segun-macrodistrito/datapackage.yaml
  title: Contrato Frictionless Data Package de PRODUCCIÓN DE ESPECTÁCULOS CULTURALES SEGÚN MACRODISTRITO
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=428&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=428
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c428-produccion-de-espectaculos-culturales-segun-macrodistrito/datapackage.yaml
    sha256: 7b46ab6786b80925066644ae6fa6986b3d953c26b6445073ddb1396b941e72fc
  distributions:
  - path: /nodes/c428-produccion-de-espectaculos-culturales-segun-macrodistrito/data.csv
    sha256: a2a8d542fe5a3508709b54b871bed1d8b09246aed321b74885b344e55f641b24
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# PRODUCCIÓN DE ESPECTÁCULOS CULTURALES SEGÚN MACRODISTRITO

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: PRODUCCIÓN DE ESPECTÁCULOS CULTURALES SEGÚN MACRODISTRITO, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `428` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Culturas - Dirección de Promoción de la Diversidad Cultural y Patrimonio Inmaterial
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-10-06T20:22:54.929Z`
- **Registros extraídos:** 288 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c428-produccion-de-espectaculos-culturales-segun-macrodistrito/datapackage.yaml) y [`data.csv`](../nodes/c428-produccion-de-espectaculos-culturales-segun-macrodistrito/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1: La producción de espectáculos culturales hace referencia a actividades en espacios públicos de libre acceso (plazas y parques). Las temáticas de las actividades responden al Calendario festivo folklórico y ritual del municipio y tienen por objetivo, llevar el hecho cultural al ciudadano, que por razones físicas o económicas no accede a la agenda cultural convencional del municipio que es llevada a cabo en Espacios Culturales (Teatros y salas) y que requieren en ciertos casos del pago de una entrada.En algunos casos, sobre todo en los Macrodistritos Rurales, la producción de espectáculos culturales es llevada a cabo en coordinación con las Unidades de Desarrollo Humano y Promoción Económica del Macrodistrito. Ejemplo: Festival de la Trucha en el Macrodistrito Zongo
- Nota 2: No se toma en cuenta los espectáculos de Ferias Dominicales del Paseo El Prado, debido a que esta información se encuentra reflejada en el cuadro de Ferias Dominicales de las Culturas del Paseo El Prado
- (1) Las actividades en la gestión 2020 se redujeron a sólo Alasita y Carnaval a partir del mes de marzo, el municipio entro en cuarentena rígida, luego flexible y el festival de villancicos en el mes de diciembre
- (2) En la gestión 2021, aún se tenían restricciones por la pandemia, es así que, en el mes de agosto se comenzaron a realizar eventos/espectáculos con aforo limitado

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c428-produccion-de-espectaculos-culturales-segun-macrodistrito/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=428&o=c`, API `GET cuadro/428`).
