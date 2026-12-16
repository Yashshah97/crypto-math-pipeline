"""
Checkpoint management for crypto math batch pipeline.

This module provides functionality to save and restore pipeline state at checkpoints,
enabling resume support in case of failures.
"""

class Checkpoint:
    def __init__(self):
        self.checkpoints = {}

    def save(self, stage_name, data):
        """
        Save checkpoint for given stage.

        Args:
            stage_name (str): Stage name to save checkpoint for.
            data: Data to save at checkpoint.

        Returns:
            None
        """
        self.checkpoints[stage_name] = data

    def load(self, stage_name):
        """
        Load saved checkpoint for given stage.

        Args:
            stage_name (str): Stage name to load checkpoint from.

        Returns:
            Data loaded from checkpoint or None if not found.
        """
        return self.checkpoints.get(stage_name)

def save_checkpoint(checkpoint_manager, stage_name, data):
    """
    Save checkpoint for given stage.

    Args:
        checkpoint_manager: Instance of Checkpoint manager.
        stage_name (str): Stage name to save checkpoint for.
        data: Data to save at checkpoint.

    Returns:
        None
    """
    checkpoint_manager.save(stage_name, data)

def load_checkpoint(checkpoint_manager, stage_name):
    """
    Load saved checkpoint for given stage.

    Args:
        checkpoint_manager: Instance of Checkpoint manager.
        stage_name (str): Stage name to load checkpoint from.

    Returns:
        Data loaded from checkpoint or None if not found.
    """
    return checkpoint_manager.load(stage_name)
