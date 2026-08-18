#!/usr/bin/env python3
"""
=============================================================================
EV Adoption Analytics: Washington State Electric Vehicle Population Intelligence
ETL Pipeline & Feature Engineering Script
=============================================================================
Author: Omved Nagre
Description:
    Automated data extraction, validation, cleaning, and feature engineering
    pipeline for Washington State Electric Vehicle Population data from Data.gov.
    Produces analysis-ready and Tableau-optimized datasets.
=============================================================================
"""

import os
import sys
import logging
import argparse
import urllib.request
import pandas as pd
import numpy as np

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

# Constants & Configurations
DATA_URL = "https://data.wa.gov/api/views/f6w7-q2d2/rows.csv?accessType=DOWNLOAD"
RAW_DATA_PATH = "data/raw/electric_vehicle_population_data.csv"
PROCESSED_DATA_PATH = "data/processed/ev_population_cleaned.csv"
TABLEAU_EXTRACT_PATH = "data/processed/ev_tableau_master.csv"
VERIFIED_RANGE_PATH = "data/processed/ev_population_verified_range.csv"

LUXURY_MAKES = {
    'TESLA', 'BMW', 'AUDI', 'PORSCHE', 'MERCEDES-BENZ', 'RIVIAN', 'LUCID', 
    'POLESTAR', 'LAND ROVER', 'JAGUAR', 'VOLVO', 'CADILLAC', 'LEXUS', 
    'GENESIS', 'LINCOLN', 'ALFA ROMEO', 'BENTLEY', 'ASTON MARTIN', 
    'ROLLS-ROYCE', 'FERRARI', 'MASERATI', 'FISKER'
}


def download_raw_data(url: str = DATA_URL, output_path: str = RAW_DATA_PATH, force: bool = False) -> str:
    """Download raw dataset from Data.gov / data.wa.gov if not already present."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    if os.path.exists(output_path) and not force:
        file_size_mb = os.path.getsize(output_path) / (1024 * 1024)
        logger.info(f"Raw dataset already exists at '{output_path}' ({file_size_mb:.2f} MB). Skipping download.")
        return output_path

    logger.info(f"Downloading EV population data from {url}...")
    try:
        urllib.request.urlretrieve(url, output_path)
        file_size_mb = os.path.getsize(output_path) / (1024 * 1024)
        logger.info(f"Successfully downloaded raw dataset to '{output_path}' ({file_size_mb:.2f} MB).")
        return output_path
    except Exception as e:
        logger.error(f"Failed to download data: {e}")
        raise


def load_raw_data(filepath: str = RAW_DATA_PATH) -> pd.DataFrame:
    """Load raw CSV data into pandas DataFrame with schema validation."""
    logger.info(f"Loading raw data from '{filepath}'...")
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Raw data file not found at '{filepath}'. Please run download first.")
    
    df = pd.read_csv(filepath, low_memory=False)
    logger.info(f"Loaded raw dataset: {df.shape[0]:,} rows, {df.shape[1]} columns.")
    return df


def clean_and_transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    Perform comprehensive data cleaning, standardization, and feature engineering.
    Engineers 9 derived columns supporting exploratory, statistical, and geospatial analysis.
    """
    logger.info("Starting data cleaning and transformation pipeline...")
    
    # 1. Standardize column names to snake_case
    clean_columns = [
        c.strip().lower()
         .replace(' ', '_')
         .replace('(', '')
         .replace(')', '')
         .replace('-', '_')
         .replace('/', '_')
        for c in df.columns
    ]
    df.columns = clean_columns
    logger.info("Standardized column names to snake_case format.")

    # 2. Handle missing / null values
    df['county'] = df['county'].fillna('Unknown')
    df['city'] = df['city'].fillna('Unknown')
    df['postal_code'] = df['postal_code'].fillna(0).astype(int).astype(str).replace('0', 'Unknown')
    df['electric_utility'] = df['electric_utility'].fillna('Unknown Utility')
    df['electric_range'] = df['electric_range'].fillna(0).astype(float)
    df['legislative_district'] = df['legislative_district'].fillna(-1).astype(int)
    
    # 3. Engineer Feature 1: EV Type Simplified (BEV vs PHEV)
    df['ev_type_simple'] = df['electric_vehicle_type'].apply(
        lambda x: 'BEV' if 'battery' in str(x).lower() else 'PHEV'
    )

    # 4. Engineer Feature 2: CAFV Eligibility Flag (Binary 1/0)
    df['cafv_eligible_flag'] = (
        df['clean_alternative_fuel_vehicle_cafv_eligibility'] == 'Clean Alternative Fuel Vehicle Eligible'
    ).astype(int)

    # 5. Engineer Feature 3: Market Segment (Mass Market vs Premium & Luxury)
    df['market_segment'] = df['make'].str.upper().apply(
        lambda m: 'Premium & Luxury' if m in LUXURY_MAKES else 'Mass Market'
    )

    # 6. Engineer Feature 4: Range Category Buckets
    def categorize_range(r):
        if pd.isna(r) or r == 0:
            return 'Unverified / Unknown'
        elif r < 50:
            return 'Short Range (<50 mi)'
        elif r < 150:
            return 'Medium Range (50-150 mi)'
        elif r < 250:
            return 'Long Range (150-250 mi)'
        else:
            return 'Ultra-Long Range (250+ mi)'

    df['range_category'] = df['electric_range'].apply(categorize_range)

    # 7. Engineer Feature 5: Adoption Wave / Era
    def categorize_wave(yr):
        if yr <= 2015:
            return 'Pioneer Era (<2016)'
        elif yr <= 2020:
            return 'Early Growth Wave (2016-2020)'
        else:
            return 'Mass Market Wave (2021+)'

    df['adoption_wave'] = df['model_year'].apply(categorize_wave)

    # 8. Engineer Feature 6: Utility Complexity Score (Count of multi-agency utility providers)
    def calc_utility_complexity(u):
        if pd.isna(u) or not str(u).strip() or str(u) == 'Unknown Utility':
            return 1
        parts = [p.strip() for p in str(u).replace('||', '|').split('|') if p.strip()]
        return max(1, len(set(parts)))

    df['utility_complexity_score'] = df['electric_utility'].apply(calc_utility_complexity)

    # 9. Engineer Feature 7: Vehicle Age (Relative to current analytical base 2026)
    current_reference_year = 2026
    df['vehicle_age'] = current_reference_year - df['model_year']

    # 10. Engineer Feature 8: Range Capability Tier
    def calc_capability_tier(r):
        if pd.isna(r) or r == 0:
            return 'Standard Compliance / Unreported'
        elif r >= 250:
            return 'Extended Range BEV'
        elif r >= 150:
            return 'Standard Range BEV'
        elif r >= 50:
            return 'City BEV / Long PHEV'
        else:
            return 'Standard PHEV'

    df['range_capability_tier'] = df['electric_range'].apply(calc_capability_tier)

    # 11. Engineer Feature 9: County Density Tier
    county_counts = df['county'].value_counts()
    def calc_county_tier(c):
        if pd.isna(c) or c == 'Unknown':
            return 'Unknown'
        cnt = county_counts.get(c, 0)
        if cnt >= 10000:
            return 'Urban Hub (>10k)'
        elif cnt >= 1000:
            return 'Suburban Corridor (1k-10k)'
        else:
            return 'Rural / Emerging (<1k)'

    df['county_density_tier'] = df['county'].apply(calc_county_tier)

    # 12. Parse Longitude and Latitude from vehicle_location (e.g. 'POINT (-122.4977 47.79802)')
    def parse_coordinates(loc_str):
        if pd.isna(loc_str) or not str(loc_str).startswith('POINT'):
            return np.nan, np.nan
        try:
            coords = str(loc_str).replace('POINT (', '').replace(')', '').split()
            return float(coords[0]), float(coords[1])
        except Exception:
            return np.nan, np.nan

    coords = df['vehicle_location'].apply(parse_coordinates)
    df['longitude'] = [c[0] for c in coords]
    df['latitude'] = [c[1] for c in coords]

    logger.info(f"Transformation complete. Cleaned dataset has {df.shape[0]:,} rows and {df.shape[1]} columns.")
    return df


def export_datasets(df: pd.DataFrame, processed_path: str = PROCESSED_DATA_PATH, tableau_path: str = TABLEAU_EXTRACT_PATH):
    """Export cleaned data, verified-range subset, and Tableau-ready master extract."""
    os.makedirs(os.path.dirname(processed_path), exist_ok=True)
    
    # 1. Main cleaned dataset
    logger.info(f"Saving full cleaned dataset to '{processed_path}'...")
    df.to_csv(processed_path, index=False)
    
    # 2. Verified range dataset (>0 miles)
    verified_df = df[df['electric_range'] > 0]
    logger.info(f"Saving verified range dataset ({len(verified_df):,} rows) to '{VERIFIED_RANGE_PATH}'...")
    verified_df.to_csv(VERIFIED_RANGE_PATH, index=False)

    # 3. Tableau master export
    logger.info(f"Saving Tableau master dataset to '{tableau_path}'...")
    df.to_csv(tableau_path, index=False)
    
    logger.info("All processed datasets exported successfully.")


def run_pipeline():
    """Execute complete end-to-end ETL pipeline."""
    logger.info("=== Starting EV Adoption Analytics ETL Pipeline ===")
    download_raw_data()
    raw_df = load_raw_data()
    cleaned_df = clean_and_transform(raw_df)
    export_datasets(cleaned_df)
    logger.info("=== ETL Pipeline Finished Successfully ===")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="EV Adoption Analytics ETL Pipeline")
    parser.add_argument("--force-download", action="store_true", help="Force re-download of raw dataset")
    args = parser.parse_args()

    if args.force_download:
        download_raw_data(force=True)
    
    run_pipeline()
