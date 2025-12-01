from enum import Enum

SUPPORTED_FILE_EXTENSIONS = [".csv", ".parquet"]


class DataReadingErrorMessages(Enum):
    INVALID_FILE_PATH_TYPE = "Invalid file path type: {type}. Expected str or Path."
    EXT_NOT_SUPPORTED = "Error loading data: File extensions {ext} is not supported. Expected one of  {supported_extensions}."
    EMPTY_DATA_FILE = "The data file is empty."
    PARSER_ERROR = "Error parsing the data file: {error}."
    UNEXPECTED_ERROR = "An unexpected error occurred: {error}."
    FILE_NOT_FOUND = "The specified file was not found: {file_path}."
