import sys
import os
import pytest
import pandas as pd
from pathlib import Path


project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if project_root not in sys.path:
    sys.path.insert(
        0, project_root
    )  # pytest claims_ml i tanımadığı için biz kendimiz tanıttık


@pytest.fixture
def test_datasets_path():
    return Path(project_root) / "tests" / "test_datasets"


@pytest.fixture
def _csv_data(test_datasets_path):
    # test_datasets_path fixture'ını bağımlılık olarak ekledik
    return pd.read_csv(test_datasets_path / "test.csv")


@pytest.fixture
def _parquet_data(test_datasets_path):
    # test_datasets_path fixture'ını bağımlılık olarak ekledik
    return pd.read_parquet(test_datasets_path / "test.parquet")

@pytest.fixture
def _empty_csv_data(test_datasets_path):
    return pd.read_csv(test_datasets_path / "test_empty.csv")