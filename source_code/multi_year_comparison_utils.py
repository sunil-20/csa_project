"""Production module: multi_year_comparison_utils.py"""
from typing import Iterable

import pandas as pd


def combine_yearly_grid_datasets(
    yearly_grid_dataframes: Iterable[pd.DataFrame],
) -> pd.DataFrame:
    """
    Combine multiple yearly grid DataFrames into one long-format DataFrame.
    """
    return pd.concat(list(yearly_grid_dataframes), ignore_index=True)


def validate_required_columns(
    dataframe: pd.DataFrame,
    required_columns: list[str],
    dataframe_name: str = "DataFrame",
) -> None:
    """
    Validate that a DataFrame contains the required columns.
    """
    missing_columns = [column for column in required_columns if column not in dataframe.columns]

    if missing_columns:
        raise ValueError(
            f"{dataframe_name} is missing required columns: {missing_columns}"
        )


def create_multi_year_wide_format_dataset(
    multi_year_grid_dataframe: pd.DataFrame,
) -> pd.DataFrame:
    """
    Pivot a long-format multi-year grid dataset to wide format where each year
    becomes a separate column.
    """
    required_columns = [
        "grid_row",
        "grid_column",
        "latitude",
        "longitude",
        "year",
        "mean_ndvi",
    ]
    validate_required_columns(
        dataframe=multi_year_grid_dataframe,
        required_columns=required_columns,
        dataframe_name="multi_year_grid_dataframe",
    )

    wide_dataframe = (
        multi_year_grid_dataframe.pivot_table(
            index=["grid_row", "grid_column", "latitude", "longitude"],
            columns="year",
            values="mean_ndvi",
        )
        .reset_index()
    )

    wide_dataframe.columns.name = None
    return wide_dataframe


def create_yearly_summary_table(
    multi_year_grid_dataframe: pd.DataFrame,
) -> pd.DataFrame:
    """
    Create a yearly summary table from a long-format multi-year grid dataset.
    """
    required_columns = ["year", "mean_ndvi"]
    validate_required_columns(
        dataframe=multi_year_grid_dataframe,
        required_columns=required_columns,
        dataframe_name="multi_year_grid_dataframe",
    )

    summary_table = (
        multi_year_grid_dataframe.groupby("year")["mean_ndvi"]
        .agg(["mean", "std", "min", "max"])
        .reset_index()
        .rename(
            columns={
                "mean": "average_grid_ndvi",
                "std": "standard_deviation_grid_ndvi",
                "min": "minimum_grid_ndvi",
                "max": "maximum_grid_ndvi",
            }
        )
    )

    return summary_table


def add_year_over_year_change_columns(
    wide_dataframe: pd.DataFrame,
    ordered_years: list[int],
) -> pd.DataFrame:
    """
    Add year-over-year NDVI change columns to a wide-format grid dataset.
    """
    wide_dataframe = wide_dataframe.copy()

    for previous_year, current_year in zip(ordered_years[:-1], ordered_years[1:]):
        change_column_name = f"change_{current_year}_{previous_year}"
        wide_dataframe[change_column_name] = (
            wide_dataframe[current_year] - wide_dataframe[previous_year]
        )

    return wide_dataframe


def create_year_over_year_change_summary_table(
    wide_dataframe: pd.DataFrame,
    ordered_years: list[int],
) -> pd.DataFrame:
    """
    Create a summary table of average and standard deviation of year-over-year
    NDVI changes.
    """
    summary_records = []

    for previous_year, current_year in zip(ordered_years[:-1], ordered_years[1:]):
        change_column_name = f"change_{current_year}_{previous_year}"

        summary_records.append(
            {
                "comparison_period": f"{current_year}-{previous_year}",
                "average_change": float(wide_dataframe[change_column_name].mean()),
                "standard_deviation_change": float(wide_dataframe[change_column_name].std()),
                "minimum_change": float(wide_dataframe[change_column_name].min()),
                "maximum_change": float(wide_dataframe[change_column_name].max()),
            }
        )

    return pd.DataFrame(summary_records)


def get_top_decline_grid_cells(
    wide_dataframe: pd.DataFrame,
    change_column_name: str,
    number_of_grid_cells: int = 10,
) -> pd.DataFrame:
    """
    Return the grid cells with the largest declines for a selected change column.
    """
    required_columns = ["grid_row", "grid_column", "latitude", "longitude", change_column_name]
    validate_required_columns(
        dataframe=wide_dataframe,
        required_columns=required_columns,
        dataframe_name="wide_dataframe",
    )

    return (
        wide_dataframe[
            ["grid_row", "grid_column", "latitude", "longitude", change_column_name]
        ]
        .sort_values(change_column_name)
        .head(number_of_grid_cells)
        .reset_index(drop=True)
    )


def summarize_positive_negative_change_shares(
    wide_dataframe: pd.DataFrame,
    change_column_name: str,
) -> dict:
    """
    Summarize the share of grid cells that declined, improved, or stayed unchanged
    for a selected year-over-year change column.
    """
    change_values = wide_dataframe[change_column_name]

    total_grid_cells = len(change_values)
    declined_grid_cells = (change_values < 0).sum()
    improved_grid_cells = (change_values > 0).sum()
    unchanged_grid_cells = (change_values == 0).sum()

    return {
        "declined_share": float(declined_grid_cells / total_grid_cells),
        "improved_share": float(improved_grid_cells / total_grid_cells),
        "unchanged_share": float(unchanged_grid_cells / total_grid_cells),
        "average_change": float(change_values.mean()),
        "minimum_change": float(change_values.min()),
        "maximum_change": float(change_values.max()),
    }
    