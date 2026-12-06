---
okf_version: '0.3'
title: Datos La Paz - Catálogo ODKN
description: Catálogo federado ODKN v0.4 (perfil OKF v0.3) de datos estadísticos abiertos del Gobierno
  Autónomo Municipal de La Paz (GAMLP).
license: CC-BY-4.0
x-odkn:
  base_uri: https://datosbolivia.github.io/lapaz/knowledge/
  tlp_ceiling: TLP:CLEAR
  prefixes:
    dct: http://purl.org/dc/terms/
    dcat: http://www.w3.org/ns/dcat#
    skos: http://www.w3.org/2004/02/skos/core#
    lapaz: https://datosbolivia.github.io/lapaz/knowledge/
  type_map:
    Classification: data
    Crosswalk: data
---

# Datos La Paz — Catálogo ODKN

Bundle federado conforme a **ODKN v0.4 sobre OKF v0.3** que reúne los **63 conjuntos de datos** actualmente curados del Municipio de La Paz (60 series del Sistema de Información Territorial — SIT GAMLP — y 3 datasets del Datatón La Paz 2026), el **índice maestro de los 615 cuadros** de `#/datos-estadisticos`, clasificaciones territoriales y contratos de acceso vivo hacia la API del SIT.

## Secciones del Bundle

* [Datasets](datasets/index.md) - 63 conjuntos de datos tabulares con contratos Frictionless (`datapackage.yaml`) y descriptores de acceso Capa 2.
* [Clasificaciones e Índices](classifications/index.md) - Clasificador de los 9 Macrodistritos e índice maestro de los 615 cuadros estadísticos del SIT.
* [Conceptos de Dominio](concepts/index.md) - Glosario semántico municipal enlazado vía SKOS y Wikidata.
* [Servicios y APIs](services/index.md) - Contrato OpenAPI 3.1 de la API REST del Portal Estadístico de La Paz.
* [Reglas Metodológicas](rules/index.md) - Directrices oficiales del GAMLP (Anexos 1–5) y convenciones de series temporales.
