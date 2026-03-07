"""Production module: input_output_utils.py"""

from pathlib import Path
from typing import Tuple

from source_code.configuration_settings import (
    SEASONAL_NDVI_RASTERS_DIRECTORY,
    NDVI_CLASSIFICATION_RASTERS_DIRECTORY,
    GRID_BASED_NDVI_DATASETS_DIRECTORY,
    MULTI_YEAR_COMPARISON_DATASETS_DIRECTORY,
    REPORT_FIGURES_DIRECTORY,
    REPORT_TABLES_DIRECTORY,
    FINAL_REPORTS_DIRECTORY,
)


def ensure_directory_exists(directory_path: Path) -> Path:
    """
    Create a directory if it does not already exist and return the path.
    """
    directory_path.mkdir(parents=True, exist_ok=True)
    return directory_path


def get_seasonal_ndvi_raster_path(county_name: str, year: int) -> Path:
    """
    Return the file path for a yearly seasonal NDVI raster.
    """
    ensure_directory_exists(SEASONAL_NDVI_RASTERS_DIRECTORY)
    return SEASONAL_NDVI_RASTERS_DIRECTORY / f"{county_name}_seasonal_ndvi_raster_{year}.tif"


def get_ndvi_classification_raster_path(county_name: str, year: int) -> Path:
    """
    Return the file path for a yearly NDVI classification raster.
    """
    ensure_directory_exists(NDVI_CLASSIFICATION_RASTERS_DIRECTORY)
    return (
        NDVI_CLASSIFICATION_RASTERS_DIRECTORY
        / f"{county_name}_ndvi_classification_raster_{year}.tif"
    )


def get_grid_based_ndvi_dataset_path(county_name: str, year: int) -> Path:
    """
    Return the file path for a yearly grid-based NDVI dataset.
    """
    ensure_directory_exists(GRID_BASED_NDVI_DATASETS_DIRECTORY)
    return (
        GRID_BASED_NDVI_DATASETS_DIRECTORY
        / f"{county_name}_grid_based_ndvi_dataset_{year}.csv"
    )


def get_multi_year_long_format_dataset_path(
    county_name: str,
    start_year: int,
    end_year: int,
) -> Path:
    """
    Return the file path for the combined long-format multi-year grid dataset.
    """
    ensure_directory_exists(MULTI_YEAR_COMPARISON_DATASETS_DIRECTORY)
    return (
        MULTI_YEAR_COMPARISON_DATASETS_DIRECTORY
        / f"{county_name}_multi_year_long_format_grid_dataset_{start_year}_{end_year}.csv"
    )


def get_multi_year_wide_format_dataset_path(
    county_name: str,
    start_year: int,
    end_year: int,
) -> Path:
    """
    Return the file path for the wide-format multi-year comparison dataset.
    """
    ensure_directory_exists(MULTI_YEAR_COMPARISON_DATASETS_DIRECTORY)
    return (
        MULTI_YEAR_COMPARISON_DATASETS_DIRECTORY
        / f"{county_name}_multi_year_wide_format_grid_dataset_{start_year}_{end_year}.csv"
    )


def get_yearly_summary_table_path(
    county_name: str,
    start_year: int,
    end_year: int,
) -> Path:
    """
    Return the file path for the yearly seasonal NDVI summary table.
    """
    ensure_directory_exists(REPORT_TABLES_DIRECTORY)
    return (
        REPORT_TABLES_DIRECTORY
        / f"{county_name}_yearly_seasonal_ndvi_summary_table_{start_year}_{end_year}.csv"
    )


def get_year_over_year_change_summary_table_path(
    county_name: str,
    start_year: int,
    end_year: int,
) -> Path:
    """
    Return the file path for the year-over-year NDVI change summary table.
    """
    ensure_directory_exists(REPORT_TABLES_DIRECTORY)
    return (
        REPORT_TABLES_DIRECTORY
        / f"{county_name}_year_over_year_ndvi_change_summary_table_{start_year}_{end_year}.csv"
    )


def get_top_decline_grid_cells_table_path(
    county_name: str,
    comparison_period_label: str,
) -> Path:
    """
    Return the file path for the top decline grid cells table for a selected comparison period.
    """
    ensure_directory_exists(REPORT_TABLES_DIRECTORY)
    return (
        REPORT_TABLES_DIRECTORY
        / f"{county_name}_top_decline_grid_cells_{comparison_period_label}.csv"
    )


def get_report_figure_path(figure_name: str) -> Path:
    """
    Return the file path for a report figure.
    """
    ensure_directory_exists(REPORT_FIGURES_DIRECTORY)
    return REPORT_FIGURES_DIRECTORY / f"{figure_name}.png"


def get_final_report_path(report_name: str, extension: str = "pdf") -> Path:
    """
    Return the file path for a final report.
    """
    ensure_directory_exists(FINAL_REPORTS_DIRECTORY)
    return FINAL_REPORTS_DIRECTORY / f"{report_name}.{extension}"


def get_growing_season_dates_for_year(
    year: int,
    season_start_month: int,
    season_start_day: int,
    season_end_month: int,
    season_end_day: int,
) -> Tuple[str, str]:
    """
    Return formatted start and end dates for a growing season year.
    """
    start_date = f"{year:04d}-{season_start_month:02d}-{season_start_day:02d}"
    end_date = f"{year:04d}-{season_end_month:02d}-{season_end_day:02d}"
    return start_date, end_date