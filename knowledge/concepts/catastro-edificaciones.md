---
type: Concept
title: Edificaciones, Permisos de Construcción y As-Built
description: Regulación de licencias de construcción, planos as-built, divisiones prediales e inventario
  de inmuebles públicos.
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
    ref: http://www.wikidata.org/entity/Q125191
  - predicate: skos:exactMatch
    ref: https://schema.org/LandmarksOrHistoricalBuildings
---

# Edificaciones, Permisos de Construcción y As-Built

> Regulación de licencias de construcción, planos as-built, divisiones prediales e inventario de inmuebles públicos.

## Resumen Ejecutivo de la Situación Municipal

El control edificatorio municipal regula el crecimiento constructivo formal mediante la aprobación de permisos de obra y planos 'as-built' (obras conforme a lo construido). Entre 2010 y 2024 se han aprobado 8.247 permisos de construcción, con el Macrodistrito Sur acaparando 2.648 licencias (32.1%), seguido por Max Paredes (1.202) y Cotahuma (1.170). Adicionalmente, se formalizaron 1.633 planos as-built que legalizan edificaciones terminadas, al tiempo que el municipio resguarda un patrimonio de 5.019 inmuebles de dominio público registrados.

### Diagnóstico de la Situación General en el Municipio

1. **Densificación Vertical:** El encarecimiento del suelo en barrios tradicionales (Miraflores, Sopocachi, Calacoto, San Miguel) ha impulsado la construcción de edificios multifamiliares de más de 10 plantas.
2. **Planos As-Built como Regularización:** La aprobación de planos as-built permite regularizar variaciones constructivas respecto a planos iniciales sin comprometer la estabilidad estructural ni retiros reglamentarios.
3. **Protección del Patrimonio Municipal:** El inventario de inmuebles municipales garantiza la reserva de predios para futuras escuelas, centros de salud y áreas verdes recreativas.

## Enlace con el Catálogo Maestro Soberano

Cruza con estadísticas del sector de la construcción e inversión inmobiliaria formal en Datos Bolivia.

Para consultar este concepto a través del SDK o CLI de DataMesh de forma federada:

```bash
# Consultar microdatos municipales del concepto
datamesh sql "SELECT * FROM 'https://datosbolivia.github.io/lapaz/raw/nodes/aprobacion-de-permisos-de-construccion-segun-macrodistrito/data.csv' LIMIT 10"
```

---

*Concepto de dominio alineado al Portal Estadístico del Municipio de La Paz.*[^sit-portal]

[^sit-portal]: Portal Estadístico del Municipio de La Paz (GAMLP).
