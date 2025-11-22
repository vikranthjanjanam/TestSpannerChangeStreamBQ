# Spanner Data Reader with Large gRPC Message Size

A simple Python script to read data from Google Cloud Spanner with gRPC message size configured to 500 MB, useful for handling large data transfers.

## Features

- Custom gRPC channel configuration with 500 MB max message size
- Simple interface to read data from Spanner tables
- Support for reading all columns or specific columns
- Environment variable configuration
- Proper error handling and resource cleanup

## Prerequisites

- Python 3.7 or higher
- Google Cloud project with Spanner instance
- Appropriate Google Cloud credentials configured

## Installation

1. Install required dependencies:

```bash
pip install -r requirements.txt
```

2. Set up Google Cloud credentials:

```bash
# Either set the environment variable
export GOOGLE_APPLICATION_CREDENTIALS="/path/to/your/credentials.json"

# Or use gcloud auth
gcloud auth application-default login
```

## Configuration

The script can be configured using environment variables or by editing the values in the `main()` function:

```bash
export GCP_PROJECT_ID="your-project-id"
export SPANNER_INSTANCE_ID="your-instance-id"
export SPANNER_DATABASE_ID="your-database-id"
export SPANNER_TABLE_NAME="your-table-name"
```

## Usage

Run the script:

```bash
python read_spanner_data.py
```

Or make it executable:

```bash
chmod +x read_spanner_data.py
./read_spanner_data.py
```

## Key Features Explained

### gRPC Message Size Configuration

The script configures gRPC channels with a 500 MB max message size for both sending and receiving:

```python
max_message_size = 500 * 1024 * 1024  # 500 MB

channel_options = [
    ("grpc.max_receive_message_length", max_message_size),
    ("grpc.max_send_message_length", max_message_size),
]
```

This allows the client to handle large data transfers without hitting gRPC message size limits.

### Available Functions

- `create_spanner_client_with_large_grpc()`: Creates a Spanner client with custom gRPC settings
- `read_data_from_spanner()`: Reads all columns from a table
- `read_data_with_columns()`: Reads specific columns from a table

## Example Modifications

To read specific columns instead of all columns, uncomment and modify the example in the `main()` function:

```python
read_data_with_columns(
    instance_id=INSTANCE_ID,
    database_id=DATABASE_ID,
    table_name=TABLE_NAME,
    columns=["column1", "column2", "column3"],
    limit=10
)
```

## Notes

- The default gRPC message size is typically 4 MB, which may not be sufficient for large data transfers
- This script sets the limit to 500 MB to accommodate large result sets
- Make sure your Spanner instance and database exist before running the script
- The script uses snapshot reads for consistency
