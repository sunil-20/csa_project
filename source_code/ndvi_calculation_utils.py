"""Production module: ndvi_calculation_utils.py"""
import ee

from source_code.google_earth_engine_utils import (
    get_cloud_masked_sentinel_2_collection,
    create_median_composite,
)


def calculate_ndvi_from_image(
    image: ee.Image,
    near_infrared_band_name: str = "B8",
    red_band_name: str = "B4",
    output_band_name: str = "NDVI",
) -> ee.Image:
    """
    Calculate NDVI from a single Earth Engine image.
    """
    return image.normalizedDifference(
        [near_infrared_band_name, red_band_name]
    ).rename(output_band_name)


def create_seasonal_ndvi_image(
    region_of_interest: ee.FeatureCollection | ee.Geometry,
    start_date: str,
    end_date: str,
    maximum_cloud_percentage: float = 40,
) -> ee.Image:
    """
    Create a seasonal NDVI image by:
    1. loading Sentinel-2 surface reflectance imagery,
    2. applying cloud masking,
    3. creating a median seasonal composite,
    4. calculating NDVI.
    """
    cloud_masked_collection = get_cloud_masked_sentinel_2_collection(
        region_of_interest=region_of_interest,
        start_date=start_date,
        end_date=end_date,
        maximum_cloud_percentage=maximum_cloud_percentage,
    )

    median_composite_image = create_median_composite(cloud_masked_collection)

    ndvi_image = calculate_ndvi_from_image(median_composite_image)

    return ndvi_image


def get_image_collection_size(
    region_of_interest: ee.FeatureCollection | ee.Geometry,
    start_date: str,
    end_date: str,
    maximum_cloud_percentage: float = 40,
) -> int:
    """
    Return the number of Sentinel-2 images available for a county and date range.
    """
    cloud_masked_collection = get_cloud_masked_sentinel_2_collection(
        region_of_interest=region_of_interest,
        start_date=start_date,
        end_date=end_date,
        maximum_cloud_percentage=maximum_cloud_percentage,
    )

    return cloud_masked_collection.size().getInfo()


def get_ndvi_min_max_statistics(
    ndvi_image: ee.Image,
    region_of_interest: ee.FeatureCollection | ee.Geometry,
    scale: int = 10,
    maximum_pixels: float = 1e9,
) -> dict:
    """
    Return minimum and maximum NDVI values for a region.
    """
    statistics = ndvi_image.reduceRegion(
        reducer=ee.Reducer.minMax(),
        geometry=region_of_interest,
        scale=scale,
        maxPixels=maximum_pixels,
    )

    return statistics.getInfo()
    
