"""
Utility functions for insurance analytics project
"""

import os
import yaml
import logging
from pathlib import Path
import pandas as pd
import numpy as np
from typing import Dict, List, Any

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


def load_config(config_path: str = "config.yaml") -> Dict[str, Any]:
    """Load configuration from YAML file."""
    try:
        with open(config_path, 'r', encoding='utf-8') as f:
            config = yaml.safe_load(f)
        logger.info(f"Configuration loaded from {config_path}")
        return config
    except FileNotFoundError:
        logger.error(f"Configuration file not found: {config_path}")
        raise


def create_directories(config: Dict[str, Any]) -> None:
    """Create necessary directories for the project."""
    directories = [
        config['data']['raw_path'],
        config['data']['processed_path'],
        config['data']['features_path'],
        config['output']['models_path'],
        config['output']['figures_path'],
        config['output']['reports_path'],
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        logger.info(f"Directory created/verified: {directory}")


def load_data(filepath: str) -> pd.DataFrame:
    """Load data from CSV or Excel file."""
    try:
        if filepath.endswith('.csv'):
            df = pd.read_csv(filepath)
        elif filepath.endswith(('.xls', '.xlsx')):
            df = pd.read_excel(filepath)
        else:
            raise ValueError(f"Unsupported file format: {filepath}")
        
        logger.info(f"Data loaded: {filepath}, Shape: {df.shape}")
        return df
    except Exception as e:
        logger.error(f"Error loading data: {e}")
        raise


def save_data(df: pd.DataFrame, filepath: str) -> None:
    """Save dataframe to CSV file."""
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        df.to_csv(filepath, index=False)
        logger.info(f"Data saved to {filepath}")
    except Exception as e:
        logger.error(f"Error saving data: {e}")
        raise


def get_data_summary(df: pd.DataFrame) -> Dict[str, Any]:
    """Generate summary statistics for the dataframe."""
    summary = {
        'shape': df.shape,
        'columns': df.columns.tolist(),
        'dtypes': df.dtypes.to_dict(),
        'missing_values': df.isnull().sum().to_dict(),
        'missing_percentage': (df.isnull().sum() / len(df) * 100).to_dict(),
        'numeric_columns': df.select_dtypes(include=[np.number]).columns.tolist(),
        'categorical_columns': df.select_dtypes(include=['object']).columns.tolist(),
    }
    return summary


def print_data_summary(df: pd.DataFrame) -> None:
    """Print comprehensive data summary."""
    summary = get_data_summary(df)
    
    print("\n" + "="*60)
    print("📊 数据集摘要 (Dataset Summary)")
    print("="*60)
    print(f"Shape: {summary['shape'][0]} rows × {summary['shape'][1]} columns")
    print(f"\n数值列 ({len(summary['numeric_columns'])}): {summary['numeric_columns']}")
    print(f"分类列 ({len(summary['categorical_columns'])}): {summary['categorical_columns']}")
    print(f"\n缺失值统计:")
    for col, count in summary['missing_values'].items():
        if count > 0:
            pct = summary['missing_percentage'][col]
            print(f"  {col}: {count} ({pct:.2f}%)")
    print("="*60 + "\n")


def handle_missing_values(df: pd.DataFrame, method: str = "median", threshold: float = 0.5) -> pd.DataFrame:
    """Handle missing values in dataframe."""
    df_copy = df.copy()
    
    # Drop columns with too many missing values
    missing_pct = (df_copy.isnull().sum() / len(df_copy)) * 100
    cols_to_drop = missing_pct[missing_pct > threshold * 100].index
    if len(cols_to_drop) > 0:
        logger.info(f"Dropping columns with >{threshold*100}% missing: {cols_to_drop.tolist()}")
        df_copy = df_copy.drop(columns=cols_to_drop)
    
    # Fill remaining missing values
    numeric_cols = df_copy.select_dtypes(include=[np.number]).columns
    categorical_cols = df_copy.select_dtypes(include=['object']).columns
    
    for col in numeric_cols:
        if df_copy[col].isnull().sum() > 0:
            if method == "mean":
                df_copy[col].fillna(df_copy[col].mean(), inplace=True)
            elif method == "median":
                df_copy[col].fillna(df_copy[col].median(), inplace=True)
    
    for col in categorical_cols:
        if df_copy[col].isnull().sum() > 0:
            df_copy[col].fillna(df_copy[col].mode()[0], inplace=True)
    
    logger.info("Missing values handled")
    return df_copy


def detect_outliers(df: pd.DataFrame, method: str = "iqr", threshold: float = 1.5) -> pd.DataFrame:
    """Detect and flag outliers in numerical columns."""
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    outlier_mask = pd.DataFrame(False, index=df.index, columns=df.columns)
    
    for col in numeric_cols:
        if method == "iqr":
            Q1 = df[col].quantile(0.25)
            Q3 = df[col].quantile(0.75)
            IQR = Q3 - Q1
            lower_bound = Q1 - threshold * IQR
            upper_bound = Q3 + threshold * IQR
            outlier_mask[col] = (df[col] < lower_bound) | (df[col] > upper_bound)
        
        elif method == "zscore":
            z_scores = np.abs((df[col] - df[col].mean()) / df[col].std())
            outlier_mask[col] = z_scores > threshold
    
    logger.info(f"Outliers detected: {outlier_mask.sum().sum()} outliers found")
    return outlier_mask
