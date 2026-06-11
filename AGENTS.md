# AGENTS.md

Guia de trabajo para agentes que colaboren en este proyecto.

## Objetivo del proyecto

Este proyecto es una guia reproducible de analisis GIS con Python para principiantes. El usuario esta aprendiendo GIS y notebooks por primera vez, asi que el proyecto debe priorizar claridad, explicacion paso a paso y reutilizacion de resultados.

El flujo actual analiza una concesion usando:

- datos vectoriales de concesion,
- imagen Sentinel-2 Level-2A,
- DEM AW3D30,
- indices NDVI y NDWI,
- relieve, pendiente y acumulacion de flujo,
- mapa final de prioridad.

El siguiente objetivo previsto es escalar el analisis a varias concesiones cercanas, usando los mismos parametros y generando un resultado unificado comparable.

## Estructura actual del proyecto

```text
c:/dev/mapas/
├── AGENTS.md
├── README.md
├── requirements.txt
├── environment.yml
├── .gitignore
├── backups/
│   └── notebooks_originales/
│       ├── 1_FundamentosGIS.ipynb
│       ├── 2_RasterReal.ipynb
│       ├── 3_Concesiones.ipynb
│       ├── 4_NDVI y NDWI.ipynb
│       ├── 5_DEM, Hillshade y Slope.ipynb
│       └── 6_Combinacion.ipynb
├── notebooks/
│   ├── 01_fundamentos_gis.ipynb
│   ├── 02_raster_real.ipynb
│   ├── 03_area_concesion.ipynb
│   ├── 04_indices_sentinel_ndvi_ndwi.ipynb
│   ├── 05_dem_relieve_pendiente.ipynb
│   ├── 06_combinacion_prioridad.ipynb
│   ├── 07_analisis_multiconcesion.ipynb
│   └── 08_vision_general_dem.ipynb
├── data/
│   ├── raw/
│   │   ├── RGB.byte.tif
│   │   ├── dem/
│   │   │   └── rasters_AW3D30/
│   │   │       ├── output_AW3D30.tif
│   │   │       └── output_AW3D30_32720.tif
│   │   └── sentinel2/
│   │       └── S2C_MSIL2A_20251011T142731_N0511_R053_T20LLL_20251011T174716.SAFE/
│   ├── aoi/
│   │   ├── concesion_1.geojson
│   │   ├── concesion_2.geojson
│   │   ├── concesion_3.geojson
│   │   └── concesiones.geojson
│   └── processed/
│       ├── acumulacion_flujo.tif
│       ├── dem_recortado.tif
│       ├── ndvi_concesion.tif
│       ├── ndwi_concesion.tif
│       ├── pendiente_concesion.tif
│       └── prioridad_concesion.tif
├── outputs/
│   ├── figures/
│   │   ├── 02_banda_1.png
│   │   ├── 02_rgb.png
│   │   ├── 04_ndvi.png
│   │   ├── 04_ndwi.png
│   │   ├── 05_dem_recortado.png
│   │   ├── 05_hillshade.png
│   │   ├── 05_pendiente.png
│   │   ├── 06_ndwi_30m.png
│   │   ├── 06_dem_base.png
│   │   ├── 06_acumulacion_flujo.png
│   │   └── 06_prioridad.png
│   ├── maps/
│   │   ├── 01_mapa_base.html
│   │   ├── 03_concesion.html
│   │   ├── 04_indices.html
│   │   └── 06_prioridad.html
│   └── reports/
│       ├── 06_resumen_prioridad.csv
│       ├── 07_resumen_por_concesion.csv
│       └── informe_final_multiconcesion.pdf
└── src/
    ├── __init__.py
    ├── config.py
    └── gis_utils.py
```

## Notebooks actuales

Los notebooks son el material principal del proyecto. Deben poder leerse en orden.

1. `01_fundamentos_gis.ipynb`
   - Introduce mapas digitales con `folium`.
   - Exporta `outputs/maps/01_mapa_base.html`.

2. `02_raster_real.ipynb`
   - Abre `data/raw/RGB.byte.tif`.
   - Explica metadatos raster, bandas y composicion RGB.
   - Exporta figuras separadas.

3. `03_area_concesion.ipynb`
   - Crea o reconstruye la concesion actual.
   - Usa CRS `EPSG:32720`.
   - Exporta `data/aoi/concesion_1.geojson`.
   - Exporta `outputs/maps/03_concesion.html`.

4. `04_indices_sentinel_ndvi_ndwi.ipynb`
   - Usa bandas Sentinel-2 `B04`, `B03`, `B08`.
   - Calcula NDVI y NDWI.
   - Recorta por concesion.
   - Exporta:
     - `data/processed/ndvi_concesion.tif`
     - `data/processed/ndwi_concesion.tif`
     - `outputs/figures/04_ndvi.png`
     - `outputs/figures/04_ndwi.png`
     - `outputs/maps/04_indices.html`

5. `05_dem_relieve_pendiente.ipynb`
   - Usa DEM AW3D30.
   - Trabaja en `EPSG:32720`.
   - Recorta DEM por concesion.
   - Calcula pendiente.
   - Crea hillshade.
   - Exporta:
     - `data/processed/dem_recortado.tif`
     - `data/processed/pendiente_concesion.tif`
     - `outputs/figures/05_dem_recortado.png`
     - `outputs/figures/05_hillshade.png`
     - `outputs/figures/05_pendiente.png`

6. `06_combinacion_prioridad.ipynb`
   - Remuestrea NDVI/NDWI a la grilla del DEM.
   - Calcula acumulacion de flujo con `pysheds`.
   - Crea prioridad con reglas por percentiles:
     - NDWI alto: percentil 75.
     - Elevacion baja: percentil 25.
     - Flujo alto: percentil 98.
   - Exporta:
     - `data/processed/prioridad_concesion.tif`
     - `data/processed/acumulacion_flujo.tif`
     - `outputs/maps/06_prioridad.html`
     - `outputs/reports/06_resumen_prioridad.csv`

7. `07_analisis_multiconcesion.ipynb`
   - Usa `data/aoi/concesiones.geojson`.
   - Analiza Concesion_1, Concesion_2 y Concesion_3 con parametros unificados.
   - Calcula umbrales sobre el area unificada:
     - NDWI alto: percentil 75.
     - Elevacion baja: percentil 25.
     - Flujo alto: percentil 98.
   - Exporta:
     - `data/processed/dem_concesiones.tif`
     - `data/processed/pendiente_concesiones.tif`
     - `data/processed/ndvi_concesiones.tif`
     - `data/processed/ndwi_concesiones.tif`
     - `data/processed/acumulacion_flujo_concesiones.tif`
     - `data/processed/prioridad_concesiones.tif`
     - `outputs/maps/07_prioridad_concesiones.html`
     - `outputs/reports/07_resumen_por_concesion.csv`

8. `08_vision_general_dem.ipynb`
   - Analiza toda la cobertura del DEM, no solo las concesiones.
   - Las concesiones se usan como referencia visual.
   - Genera vision regional de:
     - DEM/elevacion,
     - hillshade,
     - pendiente,
     - NDVI,
     - NDWI,
     - acumulacion de flujo,
     - prioridad regional.
   - Incluye prioridad configurable con perfiles:
     - `suave`: criterio exploratorio amplio.
     - `medio`: criterio intermedio.
     - `estricto`: NDWI mas alto, elevacion mas baja, flujo mas alto, pendiente maxima y area minima continua.
   - Exporta:
     - `data/processed/dem_regional.tif`
     - `data/processed/pendiente_regional.tif`
     - `data/processed/hillshade_regional.tif`
     - `data/processed/ndvi_regional.tif`
     - `data/processed/ndwi_regional.tif`
     - `data/processed/acumulacion_flujo_regional.tif`
     - `data/processed/prioridad_regional.tif`
     - `data/processed/prioridad_regional_suave.tif`
     - `data/processed/prioridad_regional_medio.tif`
     - `data/processed/prioridad_regional_estricto.tif`
     - `outputs/maps/08_prioridad_regional.html`
     - `outputs/reports/08_resumen_prioridad_configurable.csv`

## Informe final

Existe un informe final no tecnico:

- `outputs/reports/informe_final_multiconcesion.pdf`

El PDF explica:

- que muestra cada mapa unificado,
- de donde vienen los datos,
- que instituciones producen las fuentes,
- como interpretar cada mapa,
- limitaciones del estudio,
- resultados comparativos por concesion.

No debe explicar codigo. Debe estar escrito para una persona no programadora.

## Configuracion y utilidades

`src/config.py` contiene rutas y constantes compartidas:

- `PROJECT_ROOT`
- `DATA_DIR`
- `RAW_DIR`
- `AOI_DIR`
- `PROCESSED_DIR`
- `OUTPUTS_DIR`
- `MAPS_DIR`
- `FIGURES_DIR`
- `REPORTS_DIR`
- `SENTINEL_DIR`
- `DEM_DIR`
- `RGB_SAMPLE`
- `CONCESSION_GEOJSON`
- `DEM_RAW`
- `DEM_PROJECTED`
- `TARGET_CRS = "EPSG:32720"`
- `ensure_project_dirs()`
- `first_safe_dir()`
- `sentinel_band_path()`

`src/gis_utils.py` contiene funciones reutilizables:

- `require_paths()`
- `raster_summary()`
- `normalized_index()`
- `write_single_band_geotiff()`
- `save_current_figure()`
- `array_to_data_url()`
- `raster_bounds_wgs84()`

## Reglas generales

- Mantener el proyecto legible para principiantes.
- No convertir los notebooks en scripts opacos.
- Cada bloque importante debe tener Markdown antes de la celda de codigo.
- Cada grafico importante debe estar separado en su propia celda.
- Despues de cada grafico importante, agregar una interpretacion breve.
- Comentar el codigo cuando explica una decision GIS o tecnica.
- Evitar comentarios obvios como "importa libreria" o "imprime valor".
- Usar rutas relativas con `pathlib.Path`.
- No volver a introducir rutas absolutas como `C:\dev\mapas\...` dentro de notebooks, `src` o docs.
- Mantener `src/config.py` como fuente de verdad para rutas.
- Mantener `src/gis_utils.py` para funciones compartidas, no duplicar logica en cada notebook si ya existe helper.
- No borrar los notebooks originales de `backups/notebooks_originales/`.
- No sobrescribir datos crudos en `data/raw/`.
- Los datos generados deben ir a `data/processed/`, `outputs/figures/`, `outputs/maps/` o `outputs/reports/`.

## Reglas para notebooks

Cada notebook debe seguir esta estructura:

1. Titulo claro.
2. Objetivo.
3. Conceptos previos.
4. Preparar entorno y validar entradas.
5. Carga de datos.
6. Inspeccion de metadatos.
7. Procesamiento paso a paso.
8. Visualizaciones separadas.
9. Interpretacion.
10. Exportaciones.
11. Errores comunes o limitaciones.

Los graficos deben:

- tener titulo,
- tener colorbar cuando represente valores continuos,
- tener ejes ocultos si son imagenes raster,
- exportarse como PNG en `outputs/figures/`,
- mostrarse en celda separada,
- tener explicacion Markdown cercana.

El codigo debe:

- agrupar imports al inicio,
- usar nombres descriptivos en espanol,
- preservar CRS, transform, nodata y perfil al exportar GeoTIFF cuando aplique,
- convertir rasters enteros a `float32` antes de usar `NaN`,
- revisar CRS antes de recortar o combinar capas,
- evitar `plt.show()` bloqueante; usar `plt.show(block=False)`.

## Reglas GIS importantes

- CRS de trabajo actual: `EPSG:32720`.
- Folium requiere `EPSG:4326`; transformar geometria solo para mapas web.
- No calcular areas en `EPSG:4326`; usar CRS proyectado.
- Sentinel-2 usado:
  - `B04`: rojo.
  - `B03`: verde.
  - `B08`: infrarrojo cercano.
- NDVI:
  - formula: `(NIR - Rojo) / (NIR + Rojo)`.
  - sirve como indicador exploratorio de vegetacion.
- NDWI:
  - formula: `(Verde - NIR) / (Verde + NIR)`.
  - sirve como indicador exploratorio de agua/humedad.
  - NDWI alto no confirma agua real por si solo.
- DEM AW3D30:
  - resolucion aproximada de 30 m.
  - no usar para interpretar detalles finos.
- Para combinar Sentinel y DEM:
  - remuestrear indices a la grilla del DEM si se necesita comparacion pixel a pixel.
- Para `pysheds` con NumPy moderno:
  - mantener compatibilidad `np.in1d = np.isin` si `np.in1d` no existe.

## Reglas de exportacion

Todo resultado reusable debe exportarse.

Mapas:

- usar `outputs/maps/`.
- formato HTML.
- nombres con prefijo del notebook, por ejemplo `06_prioridad.html`.

Figuras:

- usar `outputs/figures/`.
- formato PNG.
- una figura por concepto importante.
- nombres claros, por ejemplo `05_pendiente.png`.

Rasters procesados:

- usar `data/processed/`.
- formato GeoTIFF.
- conservar CRS y transform.

Reportes:

- usar `outputs/reports/`.
- formato CSV cuando sea tabla simple.

## Estado de verificacion

Ultima verificacion conocida:

- Se reinstalaron dependencias en `.venv` para Python 3.14.
- Imports verificados:
  - `numpy`
  - `pandas`
  - `matplotlib`
  - `rasterio`
  - `geopandas`
  - `shapely`
  - `folium`
  - `branca`
  - `pysheds`
- Se instalo kernel local:
  - nombre: `mapas-gis`
  - display: `Python (mapas GIS)`
- Los 6 notebooks se ejecutaron en orden con resultado `TODOS OK`.

Si se cambia algun notebook, volver a ejecutar los 6 en orden antes de cerrar la tarea.

## Analisis multiconcesion

El usuario agrego 2 concesiones mas cerca de la zona actual. Ya existen 3 concesiones validadas y una capa conjunta.

Recomendacion de diseno:

- `data/aoi/concesiones.geojson` contiene todas las concesiones en una sola capa.
- Cada feature debe tener al menos:
  - `id_concesion`
  - `nombre`
  - `geometry`
- Mantener CRS `EPSG:32720`.
- Notebook creado:
  - `notebooks/07_analisis_multiconcesion.ipynb`
- Mantener los notebooks 01-06 como base de aprendizaje.

Para comparabilidad entre concesiones:

- Calcular umbrales sobre el area unificada de las concesiones, no por concesion individual.
- Usar los mismos parametros:
  - NDWI alto: percentil 75 del area unificada.
  - Elevacion baja: percentil 25 del area unificada.
  - Flujo alto: percentil 98 del area unificada.
- Generar resultado unificado:
  - `data/processed/prioridad_concesiones.tif`
  - `outputs/maps/07_prioridad_concesiones.html`
  - `outputs/figures/07_prioridad_concesiones.png`
  - `outputs/reports/07_resumen_por_concesion.csv`

Tambien generar resumen por concesion:

- area total,
- elevacion media,
- pendiente media,
- NDVI medio,
- NDWI medio,
- porcentaje de prioridad alta,
- area de prioridad alta en hectareas.

## DEM y cobertura actual

El DEM fue reemplazado por uno mas amplio en `data/raw/dem/rasters_AW3D30/output_AW3D30.tif`.

Cobertura verificada:

- DEM nuevo proyectado: `data/raw/dem/rasters_AW3D30/output_AW3D30_32720.tif`
- CRS: `EPSG:32720`
- Bounds aproximados: `(370930.58, 8564035.65, 391077.64, 8579024.57)`
- Cubre las 3 concesiones: si.

El analisis multiconcesion ya fue ejecutado correctamente una vez.

## Comandos utiles de verificacion

Verificar imports:

```powershell
.\.venv\Scripts\python.exe -c "mods=['numpy','pandas','matplotlib','rasterio','geopandas','shapely','folium','branca','pysheds']; import importlib; [print(m, 'OK', getattr(importlib.import_module(m),'__version__','')) for m in mods]"
```

Ejecutar notebooks con cuidado:

- Preferir ejecutar desde VS Code/Jupyter en orden.
- Si se usa un runner por script, evitar que `plt.show()` bloquee.
- Los notebooks actuales usan `plt.show(block=False)`.

Buscar rutas absolutas:

```powershell
rg -n --fixed-strings "C:\\" notebooks src README.md requirements.txt environment.yml .gitignore AGENTS.md
```

Nota: `AGENTS.md` contiene ejemplos de rutas y puede aparecer en esa busqueda; no cuenta como problema si la ruta esta documentando el workspace.
