---
type: Dataset
title: ESTADO DE SITUACIÓN DE LA ADMINISTRACIÓN DE PRECIOS UNITARIOS POR ACTUALIZACIONES
description: 'ESTADO DE SITUACIÓN DE LA ADMINISTRACIÓN DE PRECIOS UNITARIOS POR ACTUALIZACIONES ((En número
  de ítems)). Fuente: Secretaría Municipal de Infraestructura Pública - Dirección de Ejecución y Supervisión
  de Infraestructuras Especiales.'
resource: /nodes/c209-estado-de-situacion-de-la-administracion-de-precios-unitarios-por-actu/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-3
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c209-estado-de-situacion-de-la-administracion-de-precios-unitarios-por-actu/datapackage.yaml
  title: Contrato Frictionless Data Package de ESTADO DE SITUACIÓN DE LA ADMINISTRACIÓN DE PRECIOS UNITARIOS
    POR ACTUALIZACIONES
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=209&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=209
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:29:37Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c209-estado-de-situacion-de-la-administracion-de-precios-unitarios-por-actu/datapackage.yaml
    sha256: 64da50f2ef2dacde185490fe889df35dff47abf03b0443e611a1a7d5e5ef5ffb
  distributions:
  - path: /nodes/c209-estado-de-situacion-de-la-administracion-de-precios-unitarios-por-actu/data.csv
    sha256: fe5cb69011bd5e66f386820d9fccc039240eea99ec89645bf4c77559fe37b112
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2011-01-01'
      end: '2025-12-31'
---

# ESTADO DE SITUACIÓN DE LA ADMINISTRACIÓN DE PRECIOS UNITARIOS POR ACTUALIZACIONES

ESTADO DE SITUACIÓN DE LA ADMINISTRACIÓN DE PRECIOS UNITARIOS POR ACTUALIZACIONES.[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `209` (Capítulo 3: Grandes Cifras)
- **Fuente institucional:** Secretaría Municipal de Infraestructura Pública - Dirección de Ejecución y Supervisión de Infraestructuras Especiales
- **Unidad de medida:** (En número de ítems)
- **Última actualización SIT:** `2026-09-17T12:51:37.272Z`
- **Registros extraídos:** 192 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c209-estado-de-situacion-de-la-administracion-de-precios-unitarios-por-actu/datapackage.yaml) y [`data.csv`](../nodes/c209-estado-de-situacion-de-la-administracion-de-precios-unitarios-por-actu/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota: La información hasta la gestión 2022 fue proporcionada por la Unidad de Precios Unitarios dependiente de la Secretaria Municipal de Supervisión y Fiscalización de Obras y Servicios
- (1) El total se refiere a la suma de ítems habilitados e ítems nuevos restando aquellos que fueron bloqueados en la correspondiente actualización
- (2) Los ítems bloqueados son aquellos dados de baja por detección de inconsistencias o errores reportados en la estructura de su análisis

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c209-estado-de-situacion-de-la-administracion-de-precios-unitarios-por-actu/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=209&o=c`, API `GET cuadro/209`).
