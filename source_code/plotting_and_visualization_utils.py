"""Production module: plotting_and_visualization_utils.py"""
from pathlib import Path
from typing import Optional

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from source_code.configuration_settings import (
    DEFAULT_FIGURE_WIDTH,
    DEFAULT_FIGURE_HEIGHT,
    DEFAULT_HISTOGRAM_BINS,
)


def plot_ndvi_raster(
    ndvi_array: np.ndarray,
    title: str,
    figure_width: int = DEFAULT_FIGURE_WIDTH,
    figure_height: int = DEFAULT_FIGURE_HEIGHT,
    save_path: Optional[str | Path] = None,
) -> None:
    """
    Plot a continuous NDVI raster.
    """
    plt.figure(figsize=(figure_width, figure_height))
    plt.imshow(ndvi_array, cmap="RdYlGn")
    plt.colorbar(label="NDVI")
    plt.title(title)
    plt.axis("off")

    if save_path is not None:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, bbox_inches="tight", dpi=300)

    plt.show()


def plot_ndvi_histogram(
    ndvi_values: np.ndarray,
    title: str,
    bins: int = DEFAULT_HISTOGRAM_BINS,
    figure_width: int = DEFAULT_FIGURE_WIDTH,
    figure_height: int = 5,
    save_path: Optional[str | Path] = None,
) -> None:
    """
    Plot a histogram of NDVI values.
    """
    plt.figure(figsize=(figure_width, figure_height))
    plt.hist(ndvi_values, bins=bins)
    plt.title(title)
    plt.xlabel("NDVI value")
    plt.ylabel("Pixel count")

    if save_path is not None:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, bbox_inches="tight", dpi=300)

    plt.show()


def plot_ndvi_classification_raster(
    ndvi_class_array: np.ndarray,
    title: str,
    figure_width: int = DEFAULT_FIGURE_WIDTH,
    figure_height: int = DEFAULT_FIGURE_HEIGHT,
    save_path: Optional[str | Path] = None,
) -> None:
    """
    Plot a discrete NDVI classification raster.
    """
    plt.figure(figsize=(figure_width, figure_height))
    plt.imshow(ndvi_class_array, cmap="viridis")
    plt.colorbar(label="Vegetation Class")
    plt.title(title)
    plt.axis("off")

    if save_path is not None:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, bbox_inches="tight", dpi=300)

    plt.show()


def plot_grid_based_ndvi(
    grid_mean_array: np.ndarray,
    title: str,
    figure_width: int = DEFAULT_FIGURE_WIDTH,
    figure_height: int = DEFAULT_FIGURE_HEIGHT,
    save_path: Optional[str | Path] = None,
) -> None:
    """
    Plot a grid-based NDVI mean surface.
    """
    plt.figure(figsize=(figure_width, figure_height))
    plt.imshow(grid_mean_array, cmap="RdYlGn")
    plt.colorbar(label="Mean NDVI")
    plt.title(title)
    plt.axis("off")

    if save_path is not None:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, bbox_inches="tight", dpi=300)

    plt.show()


def plot_average_seasonal_ndvi_by_year(
    yearly_summary_table: pd.DataFrame,
    year_column_name: str = "year",
    value_column_name: str = "average_grid_ndvi",
    title: str = "Average Seasonal NDVI by Year",
    figure_width: int = DEFAULT_FIGURE_WIDTH,
    figure_height: int = 5,
    save_path: Optional[str | Path] = None,
) -> None:
    """
    Plot average seasonal NDVI by year as a line chart.
    """
    plt.figure(figsize=(figure_width, figure_height))
    plt.plot(
        yearly_summary_table[year_column_name],
        yearly_summary_table[value_column_name],
        marker="o",
    )
    plt.title(title)
    plt.xlabel("Year")
    plt.ylabel("Average Grid NDVI")
    plt.grid(True)

    if save_path is not None:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, bbox_inches="tight", dpi=300)

    plt.show()


def plot_year_over_year_change_bar_chart(
    year_over_year_change_summary_table: pd.DataFrame,
    period_column_name: str = "comparison_period",
    value_column_name: str = "average_change",
    title: str = "Average Year-over-Year Seasonal NDVI Change",
    figure_width: int = DEFAULT_FIGURE_WIDTH,
    figure_height: int = 5,
    save_path: Optional[str | Path] = None,
) -> None:
    """
    Plot average year-over-year NDVI change as a bar chart.
    """
    plt.figure(figsize=(figure_width, figure_height))
    plt.bar(
        year_over_year_change_summary_table[period_column_name],
        year_over_year_change_summary_table[value_column_name],
    )
    plt.title(title)
    plt.xlabel("Comparison Period")
    plt.ylabel("Average NDVI Change")
    plt.grid(axis="y")

    if save_path is not None:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, bbox_inches="tight", dpi=300)

    plt.show()


def plot_spatial_change_grid(
    wide_format_grid_dataframe: pd.DataFrame,
    row_column_name: str,
    column_column_name: str,
    change_value_column_name: str,
    title: str,
    figure_width: int = DEFAULT_FIGURE_WIDTH,
    figure_height: int = DEFAULT_FIGURE_HEIGHT,
    save_path: Optional[str | Path] = None,
) -> None:
    """
    Plot a spatial grid of year-over-year NDVI change.
    """
    pivoted_change_grid = wide_format_grid_dataframe.pivot(
        index=row_column_name,
        columns=column_column_name,
        values=change_value_column_name,
    )

    plt.figure(figsize=(figure_width, figure_height))
    plt.imshow(pivoted_change_grid, cmap="RdYlGn")
    plt.colorbar(label="NDVI Change")
    plt.title(title)
    plt.axis("off")

    if save_path is not None:
        save_path = Path(save_path)
        save_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, bbox_inches="tight", dpi=300)

    plt.show()

    
