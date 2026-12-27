---
type: Concept
title: Macrodistritos y Desconcentración Territorial
description: Unidad territorial, política y de gestión descentralizada del Gobierno Autónomo Municipal
  de La Paz (GAMLP).
tags:
- concepto
- planificacion-y-territorio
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
    ref: http://www.wikidata.org/entity/Q11082260
  - predicate: skos:exactMatch
    ref: https://schema.org/AdministrativeArea
  - predicate: skos:related
    path: /classifications/macrodistritos.md
---

# Macrodistritos y Desconcentración Territorial

> Unidad territorial, política y de gestión descentralizada del Gobierno Autónomo Municipal de La Paz (GAMLP).

## Resumen Ejecutivo de la Situación Municipal

El Municipio de La Paz se estructura territorialmente en 9 macrodistritos: 7 urbanos (Cotahuma, Max Paredes, Periférica, San Antonio, Centro, Mallasa, Sur) y 2 rurales (Hampaturi y Zongo). Los macrodistritos urbanos concentran más del 95% de la actividad edificatoria, comercial y de servicios del municipio, con marcadas disparidades topográficas y de consolidación de infraestructura: el Macrodistrito Sur lidera en edificación residencial formal (32% de los permisos de construcción), Centro en concentración institucional y patrimonial, mientras que Periférica, Max Paredes y San Antonio albergan la mayor densidad poblacional y comercial popular en laderas con alta demanda de obras viales, muros de contención y servicios básicos.

### Diagnóstico de la Situación General en el Municipio

1. **Patrón de Ocupación Territorial:** La topografía de quebradas, cuencas y laderas empinadas define una ocupación segregada donde las cotas altas presentan mayor vulnerabilidad geotécnica y necesidades básicas insatisfechas, mientras que la cuenca sur articula el crecimiento inmobiliario de propiedad horizontal.
2. **Desconcentración Administrativa:** Las Subalcaldías macrodistritales gestionan obras de respuesta barrial, mantenimiento de luminarias y defensivos, canalizando las demandas de las juntas vecinales y los comités de vigilancia.
3. **Preservación Rural y Recursos Hídricos:** Los macrodistritos rurales Hampaturi y Zongo desempeñan un rol estratégico en la recarga hídrica de los embalses y la generación hidroeléctrica que abastece a toda la hoyada paceña.

## Enlace con el Catálogo Maestro Soberano

Se relaciona con las delimitaciones geopolíticas y cuentas departamentales del catálogo maestro (datosbolivia.github.io/raw/nodes/pib-departamental).

Para consultar este concepto a través del SDK o CLI de DataMesh de forma federada:

```bash
# Consultar microdatos municipales del concepto
datamesh sql "SELECT * FROM 'https://datosbolivia.github.io/lapaz/raw/nodes/aprobacion-de-permisos-de-construccion-segun-macrodistrito/data.csv' LIMIT 10"
```

---

*Concepto de dominio alineado al Portal Estadístico del Municipio de La Paz.*[^sit-portal]

[^sit-portal]: Portal Estadístico del Municipio de La Paz (GAMLP).
