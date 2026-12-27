---
type: Concept
title: Distritos Catastrales y Avalúo Inmobiliario
description: Subdivisión técnica territorial del catastro municipal para empadronamiento de predios, propiedad
  horizontal y tributación.
tags:
- concepto
- planificacion-y-catastro
- lapaz
- TLP:CLEAR
sources:
- id: sit-portal
  resource: https://sitservicios.lapaz.bo/portal-estadistico/
  title: Portal Estadístico del Municipio de La Paz (GAMLP)
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
x-odkn:
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  - predicate: skos:exactMatch
    ref: https://schema.org/PostalAddress
  - predicate: skos:exactMatch
    ref: http://www.wikidata.org/entity/Q640306
---

# Distritos Catastrales y Avalúo Inmobiliario

> Subdivisión técnica territorial del catastro municipal para empadronamiento de predios, propiedad horizontal y tributación.

## Resumen Ejecutivo de la Situación Municipal

El catastro municipal paceño divide el territorio en 21 Distritos Catastrales técnicos que sirven de base para la emisión de certificaciones catastrales, registro de transferencias, avalúo fiscal y registro de edificaciones bajo el régimen de propiedad horizontal. Entre 2010 y 2024 se han emitido más de 206.000 certificaciones catastrales en el municipio, alcanzando su registro histórico más alto en la gestión 2015 con más de 23.000 trámites despachados.

### Diagnóstico de la Situación General en el Municipio

1. **Dinamismo Inmobiliario en Propiedad Horizontal:** Los distritos 18, 19 y 21 (Macrodistrito Sur) y distritos 3 y 4 (Sopocachi/Cotahuma) concentran el mayor volumen de trámites de propiedad horizontal para departamentos y oficinas.
2. **Regularización Dominial Barrial:** En los distritos periurbanos de laderas (distritos 11 al 17) la certificación catastral es el principal instrumento de seguridad jurídica sobre el suelo ante fraccionamientos históricos.
3. **SIT y Catastro Multifinalitario:** La modernización hacia sistemas georreferenciados ha permitido vincular la titularidad predial con la asignación de luminarias y servicios municipales.

## Enlace con el Catálogo Maestro Soberano

Cruza con la cartera de crédito hipotecario de vivienda y normativas de titulación en Datos Bolivia.

Para consultar este concepto a través del SDK o CLI de DataMesh de forma federada:

```bash
# Consultar microdatos municipales del concepto
datamesh sql "SELECT * FROM 'https://datosbolivia.github.io/lapaz/raw/nodes/aprobacion-de-permisos-de-construccion-segun-macrodistrito/data.csv' LIMIT 10"
```

---

*Concepto de dominio alineado al Portal Estadístico del Municipio de La Paz.*[^sit-portal]

[^sit-portal]: Portal Estadístico del Municipio de La Paz (GAMLP).
