---
type: Dataset
title: LISTADO COMPLETO Y CLASIFICACIÓN POR TIPO DE INFRAESTRUCTURA DEPORTIVA SEGÚN MACRODISTRITO Y DISTRITO
  (1)
description: 'GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO COMPLETO Y CLASIFICACIÓN POR TIPO DE INFRAESTRUCTURA
  DEPORTIVA SEGÚN MACRODISTRITO Y DISTRITO (1), 2022 (p). Fuente: Secretaría Municipal de Desarrollo Humano
  - Dirección de Salud y Deportes.'
resource: /nodes/c160-listado-completo-y-clasificacion-por-tipo-de-infraestructura-deportiva/data.csv
tags:
- lapaz
- gamlp
- sit
- capitulo-4
- TLP:CLEAR
sources:
- id: contrato-dp
  resource: /nodes/c160-listado-completo-y-clasificacion-por-tipo-de-infraestructura-deportiva/datapackage.yaml
  title: Contrato Frictionless Data Package de LISTADO COMPLETO Y CLASIFICACIÓN POR TIPO DE INFRAESTRUCTURA
    DEPORTIVA SEGÚN MACRODISTRITO Y DISTRITO (1)
- id: sit-cuadro
  resource: https://sitservicios.lapaz.bo/portal-estadistico/#/service?id=160&o=c
  title: Portal Estadístico de La Paz - Cuadro cdr_id=160
generated:
  by: antigravity/odkn-v0.4
  at: '2026-12-06T05:23:47Z'
x-odkn:
  contracts:
  - standard: tableschema/datapackage
    path: /nodes/c160-listado-completo-y-clasificacion-por-tipo-de-infraestructura-deportiva/datapackage.yaml
    sha256: 6b726f77e01e981dcb682447d3374f742ba1baef0879ea8cd254df480d287b88
  distributions:
  - path: /nodes/c160-listado-completo-y-clasificacion-por-tipo-de-infraestructura-deportiva/data.csv
    sha256: 53f382f744cf11d6478892cf8008bcaa676286401c6ca314fee361833d560d45
    media_type: text/csv
  relations:
  - predicate: dct:spatial
    ref: https://www.wikidata.org/wiki/Q1491
  coverage:
    temporal:
      start: '2022-01-01'
      end: '2022-12-31'
---

# LISTADO COMPLETO Y CLASIFICACIÓN POR TIPO DE INFRAESTRUCTURA DEPORTIVA SEGÚN MACRODISTRITO Y DISTRITO (1)

GOBIERNO AUTÓNOMO MUNICIPAL DE LA PAZ: LISTADO COMPLETO Y CLASIFICACIÓN POR TIPO DE INFRAESTRUCTURA DEPORTIVA SEGÚN MACRODISTRITO Y DISTRITO (1), 2022 (p).[^sit-cuadro]

## Metadatos del Cuadro SIT

- **ID SIT (`cdr_id`):** `160` (Capítulo 4: Anexos)
- **Fuente institucional:** Secretaría Municipal de Desarrollo Humano - Dirección de Salud y Deportes
- **Unidad de medida:** No especificada
- **Última actualización SIT:** `2026-05-26T15:54:50.879Z`
- **Registros extraídos:** 1948 filas
- **Contrato físico (Plano 0):** [`datapackage.yaml`](../nodes/c160-listado-completo-y-clasificacion-por-tipo-de-infraestructura-deportiva/datapackage.yaml) y [`data.csv`](../nodes/c160-listado-completo-y-clasificacion-por-tipo-de-infraestructura-deportiva/data.csv).[^contrato-dp]

## Notas Metodológicas del Cuadro

- Nota 1:El campo deportivo La Bombonera I fue afectado por el puente "Ferrobeni" siendo mayor el beneficio a la población el campo deportivo fue afectado.
- Nota 2:El campo deportivo Virgen El Carmen fue transformado en Parque (El terreno pertenece a ENFE residual).
- (1) El municipio de La Paz cuenta con 10 complejos deportivos y 2 palacios del deporte
- A: Corresponde a aquellos campos deportivos reglamentarios, para la práctica del deporte a nivel profesional de características de alta competencia nacional e internacional
- B: Campos deportivos en buen estado con todos los accesorios, por lo general se clasifican a complejos y polifuncionales. Son canchas con medidas estándar para la práctica amateur y profesional
- C: Campos deportivos con accesorios, enmallado, encarpetado, graderías y en algunos casos camarines y baños. Canchas barriales para el desarrollo del deporte a nivel recreativo y actividad física
- D: Campos por lo general de tierra y con medidas no estandarizadas a campos de práctica amateur
- EMAVERDE: Empresa Municipal de Áreas Verdes

[^contrato-dp]: Contrato Frictionless Data Package (`nodes/c160-listado-completo-y-clasificacion-por-tipo-de-infraestructura-deportiva/datapackage.yaml`).
[^sit-cuadro]: Portal Estadístico de La Paz (`#/service?id=160&o=c`, API `GET cuadro/160`).
