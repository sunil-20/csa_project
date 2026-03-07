# Climate-Smart Agriculture Project: Seasonal NDVI Monitoring for Tippecanoe County

## Project Summary

This project examines how vegetation conditions changed across growing seasons in Tippecanoe County, Indiana, using satellite imagery and local geospatial analysis in Python. The work is organized as a repeatable workflow that begins with seasonal NDVI generation in Google Earth Engine and continues with local raster processing, vegetation classification, grid-based aggregation, and multi-year comparison.

The central purpose of the project is to track and compare vegetation conditions across years in a consistent way. Rather than relying on a single map or a one-time visual inspection, the project creates a structured set of raster, tabular, and figure outputs that can be reviewed, compared, and reported clearly.

## What This Project Does

The project is designed to answer questions such as:

- Which growing seasons had stronger or weaker vegetation conditions?
- How did vegetation conditions change from one year to the next?
- Were changes concentrated in a few locations, or spread across much of the county?
- Which parts of the county experienced the strongest decline during weaker years?

The project currently focuses on seasonal comparison, meaning each year is summarized over the same growing-season window rather than being analyzed day by day or week by week.

## Study Area

- County: Tippecanoe County
- State: Indiana
- GEOID: 18157

The same county boundary is used across all years so that the comparison remains spatially consistent.

## Time Period Covered

The current analysis includes the following years:

- 2018
- 2019
- 2020
- 2021
- 2022
- 2023
- 2024

For each year, the growing season is defined as:

- Start date: May 1
- End date: September 30

Using the same seasonal window each year makes the year-to-year comparison more meaningful for vegetation monitoring.

## Data Source

The project uses Sentinel-2 Surface Reflectance imagery accessed through Google Earth Engine.

Key characteristics of the imagery and analysis include:

- spatial resolution of 10 meters
- seasonal filtering to the growing season only
- cloud filtering and cloud masking before NDVI calculation
- NDVI calculated from near-infrared and red spectral bands

## Workflow Overview

The project follows five main steps.

### 1. County Boundary Setup

The county boundary is loaded from the Earth Engine county boundary dataset using the county GEOID. This ensures the same spatial boundary is used throughout the project.

### 2. Seasonal NDVI Generation

For each year:

- Sentinel-2 imagery is filtered to the county boundary
- imagery is filtered to the growing season
- cloudy scenes are filtered
- cloud masking is applied
- a seasonal median composite is created
- NDVI is calculated
- the resulting seasonal NDVI image is exported as a GeoTIFF raster

### 3. Local Raster Analysis

Once each seasonal NDVI raster is downloaded locally:

- raster metadata is inspected
- summary statistics are calculated
- NDVI values are visualized
- NDVI distributions are reviewed
- raster outputs are prepared for further analysis

### 4. Vegetation Classification and Grid Aggregation

To make the seasonal NDVI easier to interpret and compare:

- NDVI is classified into vegetation condition classes
- the raster is aggregated into regular grid cells
- average NDVI is calculated for each grid cell
- yearly grid-based datasets are exported as CSV files

This converts a large pixel-based raster into a more compact spatial dataset that is easier to compare across years.

### 5. Multi-Year Comparison

The yearly grid datasets are combined into a multi-year dataset and used to:

- summarize seasonal NDVI by year
- calculate year-over-year change
- identify stronger and weaker years
- identify the largest decline period
- map spatial patterns of seasonal decline and improvement

## Main Outputs

The project produces several kinds of outputs.

### Seasonal NDVI Rasters

One raster per year showing seasonal NDVI values across the county.

### NDVI Classification Rasters

One classified raster per year grouping NDVI into vegetation condition categories.

### Grid-Based NDVI Datasets

One CSV dataset per year containing grid-level average NDVI values and coordinates.

### Multi-Year Comparison Datasets

Combined datasets used to compare vegetation conditions across all study years.

### Figures and Tables

Charts, change maps, summary tables, and report-ready outputs used for interpretation and presentation.

## Main Findings So Far

The multi-year seasonal comparison shows clear year-to-year variation in vegetation conditions across Tippecanoe County.

The main results from the current phase are:

- 2024 had the highest average seasonal NDVI in the series and appears to represent the strongest vegetation conditions among the years analyzed.
- 2021 had the lowest average seasonal NDVI in the series and appears to represent the weakest vegetation conditions.
- The largest negative year-over-year change occurred from 2020 to 2021.
- The decline from 2020 to 2021 was spatially widespread rather than limited to only a few isolated locations.
- The project identifies both temporal differences across years and spatial differences within the county.

These results show that vegetation conditions do not move in a simple straight trend from year to year. Instead, they vary across seasons, with some years clearly stronger or weaker than others.

## Why This Approach Is Useful

This workflow has several practical strengths.

### It uses the same analytical rules across all years

The same county boundary, seasonal window, cloud filtering logic, NDVI method, and grid size are used throughout the project. That consistency makes the comparison more credible.

### It goes beyond simple map viewing

Instead of stopping at visualization, the project converts raster outputs into structured datasets that can be summarized, compared, and reported.

### It supports both spatial and temporal interpretation

The analysis shows not only which years were stronger or weaker, but also where vegetation conditions changed most within the county.

### It produces reusable outputs

The outputs are organized in a way that supports reporting, website presentation, and future extension.

## Scope of the Current Phase

The current phase is focused on vegetation monitoring and comparison.

More specifically, it is designed to:

- measure seasonal vegetation conditions
- compare those conditions across years
- identify stronger and weaker growing seasons
- detect spatial patterns of decline and improvement

This scope is intentionally limited so that the workflow remains clear, consistent, and well documented.

## Important Caution

The project currently describes vegetation change, but it does not yet explain the exact cause of that change.

A lower NDVI year may be related to factors such as:

- drought
- excess moisture or flooding
- pest or disease pressure
- crop timing differences
- land use change
- urban expansion
- crop mix changes
- other environmental or management conditions

At this stage, those explanations are not being tested directly. The current results show where vegetation conditions were stronger or weaker, but they do not by themselves prove why that happened.

This is an important distinction. The current work supports careful descriptive interpretation, but not full causal attribution.

## Current Limitation

The main limitation of the current project is that the analysis is based on NDVI and related raster outputs without yet integrating supporting evidence such as:

- cropland-specific masking
- land cover change layers
- drought or weather indicators
- crop yield or acreage data
- agronomic event records

Because of that, the project should be presented as a vegetation monitoring and comparison study, not as a final explanation of agricultural or climatic causes.

## Future Extensions

Several meaningful additions can strengthen the project later, including:

- cropland-only masking to isolate agricultural land
- land cover and impervious surface analysis
- drought and weather context
- crop yield or acreage comparison
- biweekly within-season monitoring
- more reusable automation
- additional geographic areas

These additions are not part of the current phase, but the present workflow creates a solid base for them.

## Project Organization

The project is organized into notebooks, reusable source code, and generated outputs.

### Notebooks

- Google Earth Engine setup and county boundary verification
- seasonal NDVI export
- local raster analysis
- multi-year comparison
- final report figure and table generation

### Source Code

Reusable Python modules are used for:

- configuration settings
- county boundary handling
- Google Earth Engine utilities
- NDVI calculation
- raster processing
- NDVI classification
- grid aggregation
- multi-year comparison
- plotting and file path management

### Output Data

Outputs are separated by purpose, including:

- seasonal NDVI rasters
- NDVI classification rasters
- grid-based NDVI datasets
- multi-year comparison datasets
- report figures
- report tables

## What This Project Contributes

This project contributes a clear and repeatable framework for seasonal vegetation monitoring in Tippecanoe County. It combines satellite-based NDVI generation with local geospatial analysis and structured comparison across multiple years.

Its value lies in turning satellite imagery into interpretable analytical outputs that can support monitoring, reporting, and future extension. It provides a stronger foundation than a one-time map because it creates comparable datasets, summary measures, and spatial change outputs that can be examined systematically.
