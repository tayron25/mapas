from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
AOI_DIR = DATA_DIR / "aoi"
PROCESSED_DIR = DATA_DIR / "processed"

OUTPUTS_DIR = PROJECT_ROOT / "outputs"
MAPS_DIR = OUTPUTS_DIR / "maps"
FIGURES_DIR = OUTPUTS_DIR / "figures"
REPORTS_DIR = OUTPUTS_DIR / "reports"

SENTINEL_DIR = RAW_DIR / "sentinel2"
DEM_DIR = RAW_DIR / "dem" / "rasters_AW3D30"

RGB_SAMPLE = RAW_DIR / "RGB.byte.tif"
CONCESSION_GEOJSON = AOI_DIR / "concesion_1.geojson"
CONCESSIONS_GEOJSON = AOI_DIR / "concesiones.geojson"
DEM_RAW = DEM_DIR / "output_AW3D30.tif"
DEM_PROJECTED = DEM_DIR / "output_AW3D30_32720.tif"

TARGET_CRS = "EPSG:32720"


def ensure_project_dirs():
    """Create output folders used by the notebooks."""
    for path in [AOI_DIR, PROCESSED_DIR, MAPS_DIR, FIGURES_DIR, REPORTS_DIR]:
        path.mkdir(parents=True, exist_ok=True)


def first_safe_dir():
    """Return the first Sentinel-2 .SAFE folder stored in data/raw/sentinel2."""
    matches = sorted(SENTINEL_DIR.glob("*.SAFE"))
    if not matches:
        raise FileNotFoundError(f"No Sentinel-2 .SAFE folder found in {SENTINEL_DIR}")
    return matches[0]


def sentinel_band_path(band, resolution="R10m"):
    """Find a Sentinel-2 band by name, for example B04, B08 or B03."""
    safe_dir = first_safe_dir()
    matches = sorted(safe_dir.glob(f"GRANULE/*/IMG_DATA/{resolution}/*_{band}_{resolution[1:]}.jp2"))
    if not matches:
        raise FileNotFoundError(f"Band {band} at {resolution} was not found inside {safe_dir}")
    return matches[0]
