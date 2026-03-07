"""Production module: google_earth_engine_utils.py"""
from typing import Optional

import ee

from source_code.configuration_settings import GOOGLE_EARTH_ENGINE_PROJECT_ID


def initialize_earth_engine(
    project_id: Optional[str] = None,
) -> None:
    """
    Initialize the Google Earth Engine session.

    If no project_id is provided, the default project from configuration
    settings is used.
    """
    selected_project_id = project_id or GOOGLE_EARTH_ENGINE_PROJECT_ID
    ee.Initialize(project=selected_project_id)


def get_sentinel_2_surface_reflectance_collection(
    region_of_interest: ee.FeatureCollection | ee.Geometry,
    start_date: str,
    end_date: str,
    maximum_cloud_percentage: float = 40,
) -> ee.ImageCollection:
    """
    Return the Sentinel-2 Surface Reflectance image collection filtered by
    region, date range, and cloud percentage.
    """
    return (
        ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
        .filterBounds(region_of_interest)
        .filterDate(start_date, end_date)
        .filter(ee.Filter.lt("CLOUDY_PIXEL_PERCENTAGE", maximum_cloud_percentage))
    )


def apply_sentinel_2_cloud_mask(image: ee.Image) -> ee.Image:
    """
    Mask clouds and cirrus clouds in a Sentinel-2 Surface Reflectance image
    using the QA60 band, then scale reflectance values to 0-1.
    """
    quality_assurance_band = image.select("QA60")

    cloud_bit_mask = 1 << 10
    cirrus_bit_mask = 1 << 11

    clear_mask = (
        quality_assurance_band.bitwiseAnd(cloud_bit_mask).eq(0)
        .And(quality_assurance_band.bitwiseAnd(cirrus_bit_mask).eq(0))
    )

    return image.updateMask(clear_mask).divide(10000)


def get_cloud_masked_sentinel_2_collection(
    region_of_interest: ee.FeatureCollection | ee.Geometry,
    start_date: str,
    end_date: str,
    maximum_cloud_percentage: float = 40,
) -> ee.ImageCollection:
    """
    Return a cloud-masked Sentinel-2 Surface Reflectance collection.
    """
    sentinel_collection = get_sentinel_2_surface_reflectance_collection(
        region_of_interest=region_of_interest,
        start_date=start_date,
        end_date=end_date,
        maximum_cloud_percentage=maximum_cloud_percentage,
    )

    return sentinel_collection.map(apply_sentinel_2_cloud_mask)


def create_median_composite(
    image_collection: ee.ImageCollection,
) -> ee.Image:
    """
    Create a median composite image from an Earth Engine image collection.
    """
    return image_collection.median()


def export_image_to_google_drive(
    image: ee.Image,
    export_description: str,
    google_drive_folder_name: str,
    output_file_name_prefix: str,
    export_region: ee.Geometry,
    spatial_resolution_meters: int,
    maximum_pixels: float = 1e13,
) -> ee.batch.Task:
    """
    Export an Earth Engine image to Google Drive and start the task.
    """
    export_task = ee.batch.Export.image.toDrive(
        image=image,
        description=export_description,
        folder=google_drive_folder_name,
        fileNamePrefix=output_file_name_prefix,
        region=export_region,
        scale=spatial_resolution_meters,
        maxPixels=maximum_pixels,
    )

    export_task.start()
    return export_task

    