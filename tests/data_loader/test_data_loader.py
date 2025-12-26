import pytest
from claims_ml.src.data_loader import DataLoader
import pandas as pd
import re

@pytest.fixture
def data_loader():
    return DataLoader()

# expected value -1-
@pytest.mark.parametrize(
    "file_name,expected_data",
    [
        pytest.param("test.csv", "_csv_data", id="CSV file"),
        pytest.param("test.parquet", "_parquet_data", id="Parquet file"),
        pytest.param("test_empty.csv", "_empty_csv_data", id="Empty CSV file"),
    ]
)
def test_load_data_with_valid_file(data_loader, test_datasets_path, request, file_name, expected_data):
    file_path = test_datasets_path / file_name
    expected_df = request.getfixturevalue(expected_data)

    if expected_df.empty:
        with pytest.raises(ValueError, match="The data file is empty."):
            data=data_loader.load_data(file_path)
    else:
        data=data_loader.load_data(file_path)
        assert isinstance(data, pd.DataFrame)
        pd.testing.assert_frame_equal(data, expected_df)

# Expected Error Messages -1-
@pytest.mark.parametrize("extension,file_name" ,[
    ('.csv','test.csv'),
    ('.parquet','test.parquet'),
    (".csv","test.parquet.csv"),
    ('.parquet','data_file.parquet'),])
def test_check_if_file_extension_returns_correct_result(data_loader,extension,file_name):
    assert data_loader._check_if_file_extension_supported(file_name) == extension


@pytest.mark.parametrize("file_ext" ,['.xlsx','.json',".xml"])
def  test_check_if_file_extension_throws_error_for_unsupported(data_loader,file_ext ):
    with pytest.raises(ValueError,match=f"{file_ext}"):
        data_loader._check_if_file_extension_supported(f"test{file_ext}")   




@pytest.mark.parametrize(
    "invalid_path_input , error_type , error_message_match_template",
    [
        pytest.param(
            123,
            TypeError,
            "Invalid file path type: <class 'int'>. Expected str or Path.", 
            id="invalid type",
        ),
        pytest.param(
            "non_existing_file.csv",
            FileNotFoundError,
            "The specified file was not found: {path}.",
            id="file path not found",
        ),
    ]
)
def test_validate_file_path_raises_errors(data_loader, test_datasets_path, invalid_path_input, error_type, error_message_match_template):
    path_to_check = invalid_path_input
    if (
        isinstance(invalid_path_input, str)
        and "non_existing_file" in invalid_path_input
    ):
        path_to_check = test_datasets_path / invalid_path_input
    expected_message = error_message_match_template
    if "{path}" in error_message_match_template:
        expected_message = error_message_match_template.format(path=path_to_check)

    with pytest.raises(error_type, match=re.escape(expected_message)):
        data_loader._validate_file_path(path_to_check)