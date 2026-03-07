"""Production module: grid_aggregation_utils.py"""
from typing import Dict, Tuple

import numpy as np
import pandas as pd
import rasterio


def get_grid_dimensions(
    raster_array: np.ndarray,
    grid_size_in_pixels: int,
) -> Tuple[int, int]:
    """
    Return the number of grid rows and grid columns for a raster array.
    """
    number_of_rows, number_of_columns = raster_array.shape
    grid_rows = number_of_rows // grid_size_in_pixels
    grid_columns = number_of_columns // grid_size_in_pixels
    return grid_rows, grid_columns


def aggregate_raster_to_grid_mean(
    raster_array: np.ndarray,
    grid_size_in_pixels: int,
) -> np.ndarray:
    """
    Aggregate a raster array into grid cells using the mean value of each block.
    """
    grid_rows, grid_columns = get_grid_dimensions(
        raster_array=raster_array,
        grid_size_in_pixels=grid_size_in_pixels,
    )

    grid_mean_array = np.zeros((grid_rows, grid_columns))

    for grid_row_index in range(grid_rows):
        for grid_column_index in range(grid_columns):
            row_start = grid_row_index * grid_size_in_pixels
            row_end = (grid_row_index + 1) * grid_size_in_pixels
            column_start = grid_column_index * grid_size_in_pixels
            column_end = (grid_column_index + 1) * grid_size_in_pixels

            raster_block = raster_array[row_start:row_end, column_start:column_end]
            grid_mean_array[grid_row_index, grid_column_index] = np.nanmean(raster_block)

    return grid_mean_array


def convert_grid_array_to_dataframe(
    grid_mean_array: np.ndarray,
) -> pd.DataFrame:
    """
    Convert a grid mean array into a tabular DataFrame.
    """
    grid_records = []

    number_of_grid_rows, number_of_grid_columns = grid_mean_array.shape

    for grid_row_index in range(number_of_grid_rows):
        for grid_column_index in range(number_of_grid_columns):
            grid_records.append(
                {
                    "grid_row": grid_row_index,
                    "grid_column": grid_column_index,
                    "mean_ndvi": float(grid_mean_array[grid_row_index, grid_column_index]),
                }
            )

    return pd.DataFrame(grid_records)


def get_grid_cell_center_coordinates(
    reference_raster_dataset: rasterio.io.DatasetReader,
    grid_rows: int,
    grid_columns: int,
    grid_size_in_pixels: int,
) -> list[tuple[float, float]]:
    """
    Return latitude and longitude coordinates for the center of each grid cell.
    """
    coordinates = []

    for grid_row_index in range(grid_rows):
        for grid_column_index in range(grid_columns):
            center_row_pixel = grid_row_index * grid_size_in_pixels + grid_size_in_pixels // 2
            center_column_pixel = grid_column_index * grid_size_in_pixels + grid_size_in_pixels // 2

            x_coordinate, y_coordinate = (
                reference_raster_dataset.transform
                * (center_column_pixel, center_row_pixel)
            )

            coordinates.append((y_coordinate, x_coordinate))

    return coordinates


def add_coordinates_and_year_to_grid_dataframe(
    grid_dataframe: pd.DataFrame,
    coordinates: list[tuple[float, float]],
    year: int,
) -> pd.DataFrame:
    """
    Add latitude, longitude, and year columns to a grid DataFrame.
    """
    grid_dataframe = grid_dataframe.copy()
    grid_dataframe["latitude"] = [coordinate_pair[0] for coordinate_pair in coordinates]
    grid_dataframe["longitude"] = [coordinate_pair[1] for coordinate_pair in coordinates]
    grid_dataframe["year"] = year
    return grid_dataframe


def get_grid_summary_statistics(
    grid_mean_array: np.ndarray,
) -> Dict[str, float]:
    """
    Return summary statistics for a grid mean array.
    """
    return {
        "minimum_grid_value": float(np.nanmin(grid_mean_array)),
        "maximum_grid_value": float(np.nanmax(grid_mean_array)),
        "mean_grid_value": float(np.nanmean(grid_mean_array)),
        "standard_deviation_grid_value": float(np.nanstd(grid_mean_array)),
    }