#!/usr/bin/env python3
"""
Simple script to read data from Google Cloud Spanner with custom gRPC message size.
The gRPC max receive message size is set to 500 MB to handle large data transfers.
"""

import os
from google.cloud import spanner
from google.api_core import grpc_helpers
import grpc


def create_spanner_client_with_large_grpc():
    """
    Create a Spanner client with custom gRPC channel options.
    Sets max receive message length to 500 MB.
    """
    # Configure gRPC channel options
    # 500 MB = 500 * 1024 * 1024 bytes
    max_message_size = 500 * 1024 * 1024
    
    channel_options = [
        ("grpc.max_receive_message_length", max_message_size),
        ("grpc.max_send_message_length", max_message_size),
    ]
    
    # Create custom channel
    channel = grpc_helpers.create_channel(
        target="spanner.googleapis.com:443",
        options=channel_options,
    )
    
    # Create Spanner client with custom channel
    client = spanner.Client(
        project=os.environ.get("GCP_PROJECT_ID"),
        channel=channel
    )
    
    return client


def read_data_from_spanner(instance_id, database_id, table_name, limit=100):
    """
    Read data from a Spanner table.
    
    Args:
        instance_id: Spanner instance ID
        database_id: Database ID
        table_name: Table to read from
        limit: Maximum number of rows to read (default: 100)
    """
    # Create client with custom gRPC settings
    client = create_spanner_client_with_large_grpc()
    
    # Get instance and database
    instance = client.instance(instance_id)
    database = instance.database(database_id)
    
    print(f"Reading data from Spanner:")
    print(f"  Instance: {instance_id}")
    print(f"  Database: {database_id}")
    print(f"  Table: {table_name}")
    print(f"  gRPC max message size: 500 MB")
    print()
    
    # Execute a simple read query
    with database.snapshot() as snapshot:
        query = f"SELECT * FROM {table_name} LIMIT @limit"
        results = snapshot.execute_sql(
            query,
            params={"limit": limit},
            param_types={"limit": spanner.param_types.INT64}
        )
        
        row_count = 0
        for row in results:
            row_count += 1
            print(f"Row {row_count}: {row}")
        
        if row_count == 0:
            print("No rows found.")
        else:
            print(f"\nTotal rows read: {row_count}")
    
    # Close the client
    client.close()


def read_data_with_columns(instance_id, database_id, table_name, columns, limit=100):
    """
    Read specific columns from a Spanner table.
    
    Args:
        instance_id: Spanner instance ID
        database_id: Database ID
        table_name: Table to read from
        columns: List of column names to read
        limit: Maximum number of rows to read (default: 100)
    """
    client = create_spanner_client_with_large_grpc()
    instance = client.instance(instance_id)
    database = instance.database(database_id)
    
    print(f"Reading specific columns from Spanner:")
    print(f"  Instance: {instance_id}")
    print(f"  Database: {database_id}")
    print(f"  Table: {table_name}")
    print(f"  Columns: {', '.join(columns)}")
    print(f"  gRPC max message size: 500 MB")
    print()
    
    with database.snapshot() as snapshot:
        columns_str = ", ".join(columns)
        query = f"SELECT {columns_str} FROM {table_name} LIMIT @limit"
        results = snapshot.execute_sql(
            query,
            params={"limit": limit},
            param_types={"limit": spanner.param_types.INT64}
        )
        
        row_count = 0
        for row in results:
            row_count += 1
            print(f"Row {row_count}: {dict(zip(columns, row))}")
        
        if row_count == 0:
            print("No rows found.")
        else:
            print(f"\nTotal rows read: {row_count}")
    
    client.close()


def main():
    """
    Main function - configure your Spanner settings here.
    """
    # Configuration - update these values
    PROJECT_ID = os.environ.get("GCP_PROJECT_ID", "your-project-id")
    INSTANCE_ID = os.environ.get("SPANNER_INSTANCE_ID", "your-instance-id")
    DATABASE_ID = os.environ.get("SPANNER_DATABASE_ID", "your-database-id")
    TABLE_NAME = os.environ.get("SPANNER_TABLE_NAME", "your-table-name")
    
    # Set environment variable if not already set
    if "GCP_PROJECT_ID" not in os.environ:
        os.environ["GCP_PROJECT_ID"] = PROJECT_ID
    
    print("=" * 80)
    print("Spanner Data Reader with 500 MB gRPC Message Size")
    print("=" * 80)
    print()
    
    try:
        # Example 1: Read all columns
        read_data_from_spanner(
            instance_id=INSTANCE_ID,
            database_id=DATABASE_ID,
            table_name=TABLE_NAME,
            limit=10
        )
        
        # Example 2: Read specific columns (uncomment and modify as needed)
        # read_data_with_columns(
        #     instance_id=INSTANCE_ID,
        #     database_id=DATABASE_ID,
        #     table_name=TABLE_NAME,
        #     columns=["column1", "column2", "column3"],
        #     limit=10
        # )
        
    except Exception as e:
        print(f"Error reading from Spanner: {e}")
        raise


if __name__ == "__main__":
    main()
