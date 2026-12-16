import unittest
from crypto_math_pipeline import checkpoint

class TestCheckpoint(unittest.TestCase):

    def test_checkpoint_manager(self):
        manager = checkpoint.Checkpoint()
        self.assertIsInstance(manager, checkpoint.Checkpoint)

    def test_save_load_checkpoint(self):
        manager = checkpoint.Checkpoint()
        data = "test_data"
        stage_name = "stage1"
        save_checkpoint(manager, stage_name, data)
        loaded_data = load_checkpoint(manager, stage_name)
        self.assertEqual(loaded_data, data)

    def test_load_non_existent_checkpoint(self):
        manager = checkpoint.Checkpoint()
        stage_name = "non_existent_stage"
        self.assertIsNone(load_checkpoint(manager, stage_name))

if __name__ == '__main__':
    unittest.main()
