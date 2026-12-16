import unittest
from crypto_math_pipeline import utils

class TestUtils(unittest.TestCase):
    def test_get_timestamp(self):
        timestamp = utils.get_timestamp()
        self.assertIsInstance(timestamp, str)
        self.assertGreater(len(timestamp), 20)

    def test_log_info(self):
        original_stdout = sys.stdout
        captured_output = io.StringIO()
        sys.stdout = captured_output

        utils.log_info("Test message")
        output = captured_output.getvalue().strip()

        self.assertIn("[INFO]", output)
        self.assertIn("Test message", output)

        sys.stdout = original_stdout

    def test_log_error(self):
        with self.assertRaises(SystemExit) as e:
            utils.log_error("Test error")

        self.assertEqual(e.exception.code, 1)

    def test_get_checkpoint_path(self):
        checkpoint_dir = "/tmp/checkpoints"
        stage_name = "test_stage"

        path = utils.get_checkpoint_path(checkpoint_dir, stage_name)
        self.assertEqual(path, os.path.join(checkpoint_dir, f"{stage_name}.chkpt"))

if __name__ == "__main__":
    unittest.main()
