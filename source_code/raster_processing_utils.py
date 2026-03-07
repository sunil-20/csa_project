"""Production module: raster_processing_utils.py"""
from pathlib import Path
from typing import Dict, Tuple

import numpy as np
import rasterio


def open_raster(raster_path: str | Path) -> rasterio.io.DatasetReader:
    """
    Open a raster file and return the rasterio dataset object.
    """
    return rasterio.open(raster_path)


def read_raster_band_as_array(
    raster_dataset: rasterio.io.DatasetReader,
    band_number: int = 1,
) -> np.ndarray:
    """
    Read a raster band into a NumPy array.
    """
    return raster_dataset.read(band_number)


def get_raster_metadata(
    raster_dataset: rasterio.io.DatasetReader,
) -> Dict[str, object]:
    """
    Return key raster metadata in dictionary form.
    """
    return {
        "number_of_bands": raster_dataset.count,
        "raster_width": raster_dataset.width,
        "raster_height": raster_dataset.height,
        "coordinate_reference_system": str(raster_dataset.crs),
        "resolution": raster_dataset.res,
        "bounds": raster_dataset.bounds,
    }


def get_raster_array_shape(
    raster_array: np.ndarray,
) -> Tuple[int, int]:
    """
    Return raster array shape as (rows, columns).
    """
    return raster_array.shape


def get_raster_summary_statistics(
    raster_array: np.ndarray,
) -> Dict[str, float]:
    """
    Return minimum, maximum, mean, and standard deviation for a raster array.
    """
    return {
        "minimum_value": float(np.nanmin(raster_array)),
        "maximum_value": float(np.nanmax(raster_array)),
        "mean_value": float(np.nanmean(raster_array)),
        "standard_deviation": float(np.nanstd(raster_array)),
    }


def flatten_raster_array_and_remove_nan(
    raster_array: np.ndarray,
) -> np.ndarray:
    """
    Flatten a raster array to one dimension and remove NaN values.
    """
    flattened_values = raster_array.flatten()
    return flattened_values[~np.isnan(flattened_values)]


def write_single_band_raster(
    output_raster_path: str | Path,
    raster_array: np.ndarray,
    reference_raster_dataset: rasterio.io.DatasetReader,
) -> None:
    """
    Write a single-band raster array to disk using a reference raster for
    spatial metadata.
    """
    output_raster_path = Path(output_raster_path)
    output_raster_path.parent.mkdir(parents=True, exist_ok=True)

    with rasterio.open(
        output_raster_path,
        "w",
        driver="GTiff",
        height=raster_array.shape[0],
        width=raster_array.shape[1],
        count=1,
        dtype=raster_array.dtype,
        crs=reference_raster_dataset.crs,
        transform=reference_raster_dataset.transform,
    ) as destination_dataset:
        destination_dataset.write(raster_array, 1)
