"""Production module: configuration_settings.py"""
from pathlib import Path

# -----------------------------------------------------------------------------
# Project root
# -----------------------------------------------------------------------------

PROJECT_ROOT = Path(r"C:\csa_project\csa_project_final")

# -----------------------------------------------------------------------------
# Core directories
# -----------------------------------------------------------------------------

NOTEBOOKS_DIRECTORY = PROJECT_ROOT / "notebooks"
SOURCE_CODE_DIRECTORY = PROJECT_ROOT / "source_code"
OUTPUT_DATA_DIRECTORY = PROJECT_ROOT / "output_data"
SUPPORTING_DATA_DIRECTORY = PROJECT_ROOT / "supporting_data"

# -----------------------------------------------------------------------------
# Output subdirectories
# -----------------------------------------------------------------------------

SEASONAL_NDVI_RASTERS_DIRECTORY = OUTPUT_DATA_DIRECTORY / "seasonal_ndvi_rasters"
NDVI_CLASSIFICATION_RASTERS_DIRECTORY = OUTPUT_DATA_DIRECTORY / "ndvi_classification_rasters"
GRID_BASED_NDVI_DATASETS_DIRECTORY = OUTPUT_DATA_DIRECTORY / "grid_based_ndvi_datasets"
MULTI_YEAR_COMPARISON_DATASETS_DIRECTORY = OUTPUT_DATA_DIRECTORY / "multi_year_comparison_datasets"
REPORT_FIGURES_DIRECTORY = OUTPUT_DATA_DIRECTORY / "report_figures"
REPORT_TABLES_DIRECTORY = OUTPUT_DATA_DIRECTORY / "report_tables"
FINAL_REPORTS_DIRECTORY = OUTPUT_DATA_DIRECTORY / "final_reports"

# -----------------------------------------------------------------------------
# Supporting data subdirectories
# -----------------------------------------------------------------------------

RAW_DATA_DIRECTORY = SUPPORTING_DATA_DIRECTORY / "raw_data"
INTERMEDIATE_DATA_DIRECTORY = SUPPORTING_DATA_DIRECTORY / "intermediate_data"
PROCESSED_DATA_DIRECTORY = SUPPORTING_DATA_DIRECTORY / "processed_data"

# -----------------------------------------------------------------------------
# Google Earth Engine settings
# -----------------------------------------------------------------------------

GOOGLE_EARTH_ENGINE_PROJECT_ID = "smiling-spider-406217"

# -----------------------------------------------------------------------------
# County settings
# -----------------------------------------------------------------------------

COUNTY_NAME = "tippecanoe_county"
COUNTY_DISPLAY_NAME = "Tippecanoe County"
COUNTY_STATE = "Indiana"
COUNTY_GEOID = "18157"

# -----------------------------------------------------------------------------
# Temporal settings
# -----------------------------------------------------------------------------

TARGET_YEARS = [2018, 2019, 2020, 2021, 2022, 2023, 2024]

GROWING_SEASON_START_MONTH = 5
GROWING_SEASON_START_DAY = 1
GROWING_SEASON_END_MONTH = 9
GROWING_SEASON_END_DAY = 30

# -----------------------------------------------------------------------------
# Raster / grid settings
# -----------------------------------------------------------------------------

SENTINEL_SPATIAL_RESOLUTION_METERS = 10
GRID_SIZE_IN_PIXELS = 50

# -----------------------------------------------------------------------------
# NDVI classification thresholds
# -----------------------------------------------------------------------------

WATER_NON_VEGETATION_THRESHOLD = 0.0
BARE_SOIL_UPPER_THRESHOLD = 0.2
SPARSE_VEGETATION_UPPER_THRESHOLD = 0.4
MODERATE_VEGETATION_UPPER_THRESHOLD = 0.6

# -----------------------------------------------------------------------------
# Plot settings
# -----------------------------------------------------------------------------

DEFAULT_FIGURE_WIDTH = 8
DEFAULT_FIGURE_HEIGHT = 6
DEFAULT_HISTOGRAM_BINS = 50

