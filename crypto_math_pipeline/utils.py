"""
Utility functions for Crypto Math Batch Pipeline.

This module provides utility functions used throughout the project,
including logging and error handling.
"""

import os
import sys
from datetime import datetime

def get_timestamp():
    """Returns a timestamp in ISO 8601 format."""
    return datetime.now().isoformat()

def log_info(msg):
    """Logs info message with timestamp."""
    print(f"[INFO] {get_timestamp()} - {msg}")

def log_error(err):
    """Logs error message with timestamp and exits the program."""
    print(f"[ERROR] {get_timestamp()} - {err}")
    sys.exit(1)

def get_checkpoint_path(checkpoint_dir, stage_name):
    """
    Returns the path to a checkpoint file.

    Args:
        checkpoint_dir (str): Directory where checkpoints are stored.
        stage_name (str): Name of the pipeline stage.

    Returns:
        str: Path to the checkpoint file.
    """
    return os.path.join(checkpoint_dir, f"{stage_name}.chkpt")

def load_checkpoint(checkpoint_path):
    """
    Loads a checkpoint from a file.

    Args:
        checkpoint_path (str): Path to the checkpoint file.

    Returns:
        dict or None: Loaded checkpoint data, or None if file does not exist.
    """
    try:
        with open(checkpoint_path, "rb") as f:
            return pickle.load(f)
    except FileNotFoundError:
        return None
