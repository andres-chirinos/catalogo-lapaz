---
type: Rule
title: Directrices Estadísticas y Convenciones Metodológicas del GAMLP
description: Marco metodológico oficial del Portal Estadístico del Municipio de La Paz (Anexos 1 a 5)
  sobre imputación, estilo, convenciones de series preliminares y fichas técnicas.
tags:
- rule
- metodologia
- gamlp
- lapaz
- TLP:CLEAR
sources:
- id: anexo1-directrices
  resource: https://sitservicios.lapaz.bo/portal-estadistico/assets/pdf/ANEXO%201%20DIRECTRICES%20GENERALES%202022.pdf
  title: 'Anexo 1: Directrices Generales del Portal Estadístico (GAMLP, 2022)'
- id: anexo2-imputacion
  resource: https://sitservicios.lapaz.bo/portal-estadistico/assets/pdf/ANEXO%202%20MANUAL%20DE%20IMPUTACION%202022.pdf
  title: 'Anexo 2: Manual de Imputación (GAMLP, 2022)'
- id: anexo4-convenciones
  resource: https://sitservicios.lapaz.bo/portal-estadistico/assets/pdf/ANEXO%204%20CONVENCIONES%20METODOLOGICAS%202022.pdf
  title: 'Anexo 4: Convenciones Metodológicas (GAMLP, 2022)'
- id: anexo5-ficha-tecnica
  resource: https://sitservicios.lapaz.bo/portal-estadistico/assets/pdf/Anexo5_Manual_Ficha_Tecnica_Metodologica%202024.pdf
  title: 'Anexo 5: Manual de Ficha Técnica Metodológica (GAMLP, 2024)'
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:15:43Z'
---

# Directrices Estadísticas y Convenciones Metodológicas del GAMLP

El Sistema de Información Territorial (SIT) y la Secretaría Municipal de Gestión Eficiente del GAMLP publican los cuadros del Portal Estadístico de La Paz bajo cinco anexos normativos oficiales.[^anexo1-directrices]

## Convenciones de Series Temporales

- **`(p)` Preliminar:** Los valores del último periodo publicado son preliminares y están sujetos a revisión en la siguiente gestión del anuario.[^anexo4-convenciones]
- **`(pry)` Proyectado:** Cifras derivadas de proyecciones demográficas o estimaciones intercensales.[^anexo4-convenciones]
- **Imputación y valores faltantes:** Los criterios de tratamiento de datos faltantes y validación siguen el Manual de Imputación 2022.[^anexo2-imputacion]
- **Fichas técnicas metodológicas:** La estructura de documentación por indicador se rige por el Manual de Ficha Técnica Metodológica 2024.[^anexo5-ficha-tecnica]

## Convenciones de Ingesta en ODKN

- Los archivos CSV descargados desde `#/datos-abiertos` llegan delimitados por punto y coma (`;`) en UTF-8 y se normalizan a coma (`,`) UTF-8 con finales de línea LF en Plano 0.
- La detección de cambios del portal usa `cdr_fecha_actualizacion` y `dab_fecha_actualizacion` en `.odkn/drift/` sin alterar firmas humanas (`verified[]`) en los archivos Markdown.

[^anexo1-directrices]: Anexo 1: Directrices Generales del Portal Estadístico (GAMLP, 2022).
[^anexo2-imputacion]: Anexo 2: Manual de Imputación (GAMLP, 2022).
[^anexo4-convenciones]: Anexo 4: Convenciones Metodológicas (GAMLP, 2022).
[^anexo5-ficha-tecnica]: Anexo 5: Manual de Ficha Técnica Metodológica (GAMLP, 2024).
