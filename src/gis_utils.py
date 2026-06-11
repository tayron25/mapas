import base64
from io import BytesIO

import numpy as np


def require_paths(paths):
    """Fail early with a clear message when an input file is missing."""
    missing = [str(path) for path in paths if not path.exists()]
    if missing:
        joined = "\n".join(missing)
        raise FileNotFoundError(f"Missing required input file(s):\n{joined}")


def raster_summary(src):
    """Return the main metadata a beginner should inspect before analysis."""
    return {
        "crs": str(src.crs),
        "width": src.width,
        "height": src.height,
        "bands": src.count,
        "resolution": src.res,
        "bounds": src.bounds,
        "nodata": src.nodata,
        "dtype": src.dtypes[0],
    }


def normalized_index(numerator_a, numerator_b):
    """Calculate (a - b) / (a + b), protecting the notebook from divide-by-zero warnings."""
    numerator_a = numerator_a.astype("float32")
    numerator_b = numerator_b.astype("float32")
    with np.errstate(divide="ignore", invalid="ignore"):
        result = (numerator_a - numerator_b) / (numerator_a + numerator_b)
    result[~np.isfinite(result)] = np.nan
    return result


def write_single_band_geotiff(path, array, reference_profile, transform=None, nodata=np.nan, dtype="float32"):
    """Write one processed raster and preserve spatial metadata from the source raster."""
    profile = reference_profile.copy()
    profile.update(
        driver="GTiff",
        height=array.shape[0],
        width=array.shape[1],
        count=1,
        dtype=dtype,
        nodata=nodata,
    )
    if transform is not None:
        profile.update(transform=transform)
    path.parent.mkdir(parents=True, exist_ok=True)
    import rasterio

    with rasterio.open(path, "w", **profile) as dst:
        dst.write(array.astype(dtype), 1)


def save_current_figure(path, dpi=150):
    """Save the active matplotlib figure to the standard outputs folder."""
    path.parent.mkdir(parents=True, exist_ok=True)
    import matplotlib.pyplot as plt

    plt.tight_layout()
    plt.savefig(path, dpi=dpi, bbox_inches="tight")


def array_to_data_url(array, cmap_name="viridis", vmin=None, vmax=None):
    """Convert a 2D array to a transparent PNG data URL for Folium overlays."""
    import matplotlib.pyplot as plt

    data = np.array(array, dtype="float32")
    data[~np.isfinite(data)] = np.nan
    if vmin is None:
        vmin = np.nanpercentile(data, 2)
    if vmax is None:
        vmax = np.nanpercentile(data, 98)
    scaled = np.clip((data - vmin) / (vmax - vmin), 0, 1)
    rgba = plt.get_cmap(cmap_name)(scaled)
    rgba[..., 3] = np.where(np.isnan(data), 0, 0.72)

    buffer = BytesIO()
    plt.imsave(buffer, rgba, format="png")
    encoded = base64.b64encode(buffer.getvalue()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def raster_bounds_wgs84(bounds, crs):
    """Convert raster bounds to the [[south, west], [north, east]] format Folium expects."""
    from rasterio.warp import transform_bounds

    west, south, east, north = transform_bounds(crs, "EPSG:4326", *bounds, densify_pts=21)
    return [[south, west], [north, east]]
