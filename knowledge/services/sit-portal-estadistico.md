---
type: API Endpoint
title: API del Portal Estadístico del Municipio de La Paz (SIT)
description: 'Servicio HTTP/REST JSON y CSV del Portal Estadístico del GAMLP que expone los 615 cuadros
  de #/datos-estadisticos y los 59 datasets de #/datos-abiertos.'
resource: https://sitservicios.lapaz.bo/portal-estadistico/
tags:
- api
- sit
- lapaz
- gamlp
- TLP:CLEAR
sources:
- id: sit-portal
  resource: https://sitservicios.lapaz.bo/portal-estadistico/
  title: Portal Estadístico del Municipio de La Paz (GAMLP)
- id: openapi-sit
  resource: /services/sit-portal-estadistico.openapi.yaml
  title: Especificación OpenAPI 3.1 documentada del servicio SIT
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  contracts:
  - standard: openapi/3.1.0
    path: /services/sit-portal-estadistico.openapi.yaml
    sha256: 64228061276c7e2c63845aa428721313f51cfa33cd540f0443b1f85e298f8b3e
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:related
    path: /classifications/cuadros-sit-indice.md
---

# API del Portal Estadístico del Municipio de La Paz (SIT)

El Portal Estadístico del GAMLP consume endpoints REST JSON/CSV a través del proxy `https://sitservicios.lapaz.bo/proxy2.jsp?url=http://gmlpsr00036:8081/`.[^sit-portal]

El contrato OpenAPI 3.1 en `sit-portal-estadistico.openapi.yaml` documenta las rutas de consulta para:
- Descubrimiento e índice de los 615 cuadros (`POST /cuadro/indice`, `GET /cuadro/{cdr_id}`, `POST /cuadro/last-update`).[^openapi-sit]
- Catálogo y descarga directa en CSV de `#/datos-abiertos` (`POST /dato-abierto/categoria`, `GET /dato-abierto/download/{dab_id}`).[^openapi-sit]

[^sit-portal]: Portal Estadístico del Municipio de La Paz (GAMLP).
[^openapi-sit]: Contrato OpenAPI 3.1 de los endpoints observados del SIT.
