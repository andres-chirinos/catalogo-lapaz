---
type: Dataset
title: HOSPITALES Y CENTROS DE SALUD POR NIVELES DE ATENCIÓN
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: HOSPITALES Y CENTROS DE SALUD POR NIVELES DE ATENCIÓN,
  2010 - 2021 (p) ((En número)). Fuente: Secretaría Municipal de Desarrollo Humano - Dirección de Salud
  y Deportes.'
resource: /nodes/c162-hospitales-y-centros-de-salud-por-niveles-de-atencion/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c162-hospitales-y-centros-de-salud-por-niveles-de-atencion/datapackage.yaml
  title: Contrato Frictionless Data Package de HOSPITALES Y CENTROS DE SALUD POR NIVELES DE ATENCIÓN
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=162&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=162
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:26:04Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c162-hospitales-y-centros-de-salud-por-niveles-de-atencion/datapackage.yaml
    sha256: db36a7a3253aaa523a06c443b3ed0da81a7f4002a5002d79c5585ca5fe669618
  distributions:
  - path: /nodes/c162-hospitales-y-centros-de-salud-por-niveles-de-atencion/data.csv
    sha256: 714c72f98d946d9dd1ff3e6456543e2b89714b2435df83b9a8c5a5178b92af62
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2010-01-01'
      end: '2025-12-31'
---

# HOSPITALES Y CENTROS DE SALUD POR NIVELES DE ATENCIÓN

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: HOSPITALES Y CENTROS DE SALUD POR NIVELES DE ATENCIÓN, 2010 - 2021 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `162` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** (En número)
- **Última actualización SIT:** `2026-05-21T16:59:58.874Z`
- **Registros extraídos:** 48 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c162-hospitales-y-centros-de-salud-por-niveles-de-atencion/datapackage.yaml) y [`data.csv`](../nodes/c162-hospitales-y-centros-de-salud-por-niveles-de-atencion/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: Para el año 2011, dos centros cesaron en la prestación del servicio, para el 2012 una ceso sus servicios (Cs. Cotahuma)
- (1) Primer Nivel de Atención: Corresponde a las modalidades de atención cuya oferta se enmarca en el auto - cuidado de la salud, la atención ambulatoria y la internación de tránsito. Este nivel está conformado por los Centros de Salud con y sin camas Segundo Nivel de Atención: Incluye las modalidades de atención que requieren atención ambulatoria de mayor complejidad y la internación hospitalaria en las cuatro especialidades básicas (medicina interna, cirugía, pediatría y gineco-obstetricia, con apoyo de anestesiología y opcionalmente traumatología) y sus servicios complementarios de diagnóstico Tercer Nivel de Atención: Incorpora la modalidad de atención que corresponde a la consulta ambulatoria de alta complejidad y de internación hospitalaria de especialidades y subespecialidades. Este nivel está conformado por el Hospital General e Institutos y Hospitales Especializados. Los institutos Nacionales de Investigación tienen la responsabilidad de contribuir al mejoramiento de la salud en todos los niveles del Sistema Nacional de Salud
- (2) El criterio utilizado con la base del SNIS corresponde al periodo 2010 - 2011, Sede La Paz, Provincia Murillo, Municipio La Paz, Nivel, Subsector Público
- (3) No incluye Cajas de Salud de seguro social, ONG's, Privados y tampoco FF.AA. de la Nación
- ONG: Organismo no Gubernamental
- FF.AA.: Fuerzas Armadas
- SNIS: Sistema Nacional de Información en Salud

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c162-hospitales-y-centros-de-salud-por-niveles-de-atencion/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=162&o=c`, API `GET cuadro/162`).
