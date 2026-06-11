# Proyecto GIS reproducible

Este proyecto organiza una primera exploracion GIS con Python: mapas base, datos vectoriales, rasters, Sentinel-2, DEM, indices NDVI/NDWI, relieve y una combinacion final de prioridad dentro de una concesion.

Los notebooks estan escritos como guia para principiantes. La idea es poder leerlos en orden, entender que hace cada celda y volver a generar los mapas y archivos procesados.

## Estructura

- `notebooks/`: notebooks limpios y numerados.
- `backups/notebooks_originales/`: notebooks originales antes de la reorganizacion.
- `data/raw/`: datos originales, como Sentinel-2, DEM y `RGB.byte.tif`.
- `data/aoi/`: area de interes o concesion en GeoJSON.
- `data/processed/`: rasters y vectores generados por los notebooks.
- `outputs/maps/`: mapas HTML interactivos.
- `outputs/figures/`: figuras PNG exportadas.
- `outputs/reports/`: tablas y resumenes exportados.
- `src/`: configuracion y funciones reutilizables.

## Instalacion

Se recomienda crear un entorno nuevo porque la `.venv` anterior puede estar rota o apuntar a otra version de Python. Para GIS en Windows, Python 3.11 o 3.12 suele ser mas estable que versiones muy nuevas.

Opcion recomendada con Conda:

```powershell
conda env create -f environment.yml
conda activate mapas-gis
python -m ipykernel install --sys-prefix --name mapas-gis --display-name "Python (mapas GIS)"
```

Opcion con `venv` y `pip`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m ipykernel install --sys-prefix --name mapas-gis --display-name "Python (mapas GIS)"
```

Luego abre Jupyter o VS Code y selecciona el kernel `Python (mapas GIS)`.

## Orden de ejecucion

1. `notebooks/01_fundamentos_gis.ipynb`
2. `notebooks/02_raster_real.ipynb`
3. `notebooks/03_area_concesion.ipynb`
4. `notebooks/04_indices_sentinel_ndvi_ndwi.ipynb`
5. `notebooks/05_dem_relieve_pendiente.ipynb`
6. `notebooks/06_combinacion_prioridad.ipynb`
7. `notebooks/07_analisis_multiconcesion.ipynb`
8. `notebooks/08_vision_general_dem.ipynb`

Cada notebook declara sus entradas, explica los conceptos basicos, valida archivos y exporta resultados.

## Datos esperados

Los datos actuales quedaron organizados asi:

- Sentinel-2 SAFE: `data/raw/sentinel2/*.SAFE`
- DEM AW3D30: `data/raw/dem/rasters_AW3D30/`
- Raster de ejemplo: `data/raw/RGB.byte.tif`
- Concesion: `data/aoi/concesion_1.geojson`

El CRS de trabajo del proyecto es `EPSG:32720` porque los datos de la concesion estan en UTM zona 20 sur. Trabajar en UTM permite medir distancias y areas en metros.

## Salidas principales

- Mapas HTML reutilizables en `outputs/maps/`.
- Figuras PNG en `outputs/figures/`.
- GeoTIFF procesados en `data/processed/`.
- GeoJSON de la concesion en `data/aoi/`.
- Analisis multiconcesion en:
  - `data/aoi/concesiones.geojson`
  - `data/processed/prioridad_concesiones.tif`
  - `outputs/maps/07_prioridad_concesiones.html`
  - `outputs/reports/07_resumen_por_concesion.csv`
  - `outputs/reports/informe_final_multiconcesion.pdf`
- Vision regional de toda la cobertura del DEM:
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

## Prioridad configurable

El notebook `08_vision_general_dem.ipynb` incluye tres perfiles para comparar criterios de seleccion:

- `suave`: conserva mas areas candidatas y sirve para exploracion amplia.
- `medio`: exige que coincidan mas condiciones favorables.
- `estricto`: deja solo zonas con NDWI alto, elevacion baja, flujo muy alto, pendiente baja y area minima continua.

Estos perfiles no prueban la existencia de agua, mineralizacion o valor economico. Sirven para reducir incertidumbre y ordenar mejor donde mirar primero.

## Limitaciones importantes

- NDVI y NDWI son indicadores exploratorios; no reemplazan validacion de campo.
- NDWI alto puede indicar agua, humedad, sombra o superficies con respuesta espectral parecida.
- El DEM AW3D30 tiene resolucion aproximada de 30 m, por lo que detalles pequenos pueden perderse.
- El mapa final de prioridad usa percentiles como criterio simple de aprendizaje, no como modelo definitivo.
