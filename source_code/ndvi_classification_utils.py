"""Production module: ndvi_classification_utils.py"""

from typing import Dict

import numpy as np

from source_code.configuration_settings import (
    WATER_NON_VEGETATION_THRESHOLD,
    BARE_SOIL_UPPER_THRESHOLD,
    SPARSE_VEGETATION_UPPER_THRESHOLD,
    MODERATE_VEGETATION_UPPER_THRESHOLD,
)


def classify_ndvi_array(
    ndvi_array: np.ndarray,
) -> np.ndarray:
    """
    Classify a continuous NDVI array into discrete vegetation classes.

    Class definitions:
    0 = water / non-vegetation
    1 = bare soil / urban
    2 = sparse vegetation
    3 = moderate vegetation
    4 = dense vegetation
    """
    ndvi_class_array = np.zeros_like(ndvi_array)

    ndvi_class_array[ndvi_array < WATER_NON_VEGETATION_THRESHOLD] = 0
    ndvi_class_array[
        (ndvi_array >= WATER_NON_VEGETATION_THRESHOLD)
        & (ndvi_array < BARE_SOIL_UPPER_THRESHOLD)
    ] = 1
    ndvi_class_array[
        (ndvi_array >= BARE_SOIL_UPPER_THRESHOLD)
        & (ndvi_array < SPARSE_VEGETATION_UPPER_THRESHOLD)
    ] = 2
    ndvi_class_array[
        (ndvi_array >= SPARSE_VEGETATION_UPPER_THRESHOLD)
        & (ndvi_array < MODERATE_VEGETATION_UPPER_THRESHOLD)
    ] = 3
    ndvi_class_array[ndvi_array >= MODERATE_VEGETATION_UPPER_THRESHOLD] = 4

    return ndvi_class_array


def calculate_ndvi_class_proportions(
    ndvi_values: np.ndarray,
) -> Dict[str, float]:
    """
    Calculate class proportions from a one-dimensional NDVI values array.
    """
    total_values = len(ndvi_values)

    water_non_vegetation_count = np.sum(
        ndvi_values < WATER_NON_VEGETATION_THRESHOLD
    )
    bare_soil_urban_count = np.sum(
        (ndvi_values >= WATER_NON_VEGETATION_THRESHOLD)
        & (ndvi_values < BARE_SOIL_UPPER_THRESHOLD)
    )
    sparse_vegetation_count = np.sum(
        (ndvi_values >= BARE_SOIL_UPPER_THRESHOLD)
        & (ndvi_values < SPARSE_VEGETATION_UPPER_THRESHOLD)
    )
    moderate_vegetation_count = np.sum(
        (ndvi_values >= SPARSE_VEGETATION_UPPER_THRESHOLD)
        & (ndvi_values < MODERATE_VEGETATION_UPPER_THRESHOLD)
    )
    dense_vegetation_count = np.sum(
        ndvi_values >= MODERATE_VEGETATION_UPPER_THRESHOLD
    )

    return {
        "water_non_vegetation_share": float(
            water_non_vegetation_count / total_values
        ),
        "bare_soil_urban_share": float(
            bare_soil_urban_count / total_values
        ),
        "sparse_vegetation_share": float(
            sparse_vegetation_count / total_values
        ),
        "moderate_vegetation_share": float(
            moderate_vegetation_count / total_values
        ),
        "dense_vegetation_share": float(
            dense_vegetation_count / total_values
        ),
    }


def get_ndvi_class_legend() -> Dict[int, str]:
    """
    Return the NDVI class legend.
    """
    return {
        0: "water / non-vegetation",
        1: "bare soil / urban",
        2: "sparse vegetation",
        3: "moderate vegetation",
        4: "dense vegetation",
    }


    