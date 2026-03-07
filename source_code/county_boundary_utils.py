"""Production module: county_boundary_utils.py"""

from typing import Dict

import ee


# -----------------------------------------------------------------------------
# County registry
# -----------------------------------------------------------------------------

COUNTY_REGISTRY: Dict[str, Dict[str, str]] = {
    "tippecanoe_county": {
        "display_name": "Tippecanoe County",
        "state": "Indiana",
        "geoid": "18157",
    },
    # Future counties can be added here, for example:
    # "story_county": {
    #     "display_name": "Story County",
    #     "state": "Iowa",
    #     "geoid": "19169",
    # },
}


# -----------------------------------------------------------------------------
# Earth Engine county boundary loaders
# -----------------------------------------------------------------------------

def get_county_feature_collection_by_geoid(geoid: str) -> ee.FeatureCollection:
    """
    Return a county boundary FeatureCollection from TIGER/2018/Counties
    filtered by GEOID.
    """
    return (
        ee.FeatureCollection("TIGER/2018/Counties")
        .filter(ee.Filter.eq("GEOID", geoid))
    )


def get_county_feature_collection_by_name(county_name: str) -> ee.FeatureCollection:
    """
    Return a county boundary FeatureCollection using a registered county name.
    """
    county_metadata = get_county_metadata(county_name)
    geoid = county_metadata["geoid"]
    return get_county_feature_collection_by_geoid(geoid)


def get_county_geometry_by_name(county_name: str) -> ee.Geometry:
    """
    Return the geometry for a registered county.
    """
    county_feature_collection = get_county_feature_collection_by_name(county_name)
    return county_feature_collection.geometry()


# -----------------------------------------------------------------------------
# County metadata helpers
# -----------------------------------------------------------------------------

def get_county_metadata(county_name: str) -> Dict[str, str]:
    """
    Return metadata for a registered county.
    """
    if county_name not in COUNTY_REGISTRY:
        available_counties = ", ".join(sorted(COUNTY_REGISTRY.keys()))
        raise ValueError(
            f"County '{county_name}' is not registered. "
            f"Available counties: {available_counties}"
        )

    return COUNTY_REGISTRY[county_name]


def get_county_display_name(county_name: str) -> str:
    """
    Return the display name for a registered county.
    """
    return get_county_metadata(county_name)["display_name"]


def get_county_state(county_name: str) -> str:
    """
    Return the state name for a registered county.
    """
    return get_county_metadata(county_name)["state"]


def get_county_geoid(county_name: str) -> str:
    """
    Return the GEOID for a registered county.
    """
    return get_county_metadata(county_name)["geoid"]


def list_registered_counties() -> list[str]:
    """
    Return a sorted list of all registered county names.
    """
    return sorted(COUNTY_REGISTRY.keys())
    