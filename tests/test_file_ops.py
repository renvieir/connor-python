"""
Unit Tests for file_ops module
"""
import unittest
import os
import json
import tempfile
from src.file_ops import FileOperations


class TestFileOps(unittest.TestCase):
    """Test cases for file operations"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.temp_dir = tempfile.mkdtemp()
        self.test_txt_file = os.path.join(self.temp_dir, 'test.txt')
        self.test_json_file = os.path.join(self.temp_dir, 'test.json')
        self.file_ops = FileOperations()
    
    def tearDown(self):
        """Clean up after tests"""
        import shutil
        shutil.rmtree(self.temp_dir)
    
    def test_write_and_read_text_file(self):
        """Test writing and reading text files"""
        content = "Hello, World!"
        self.file_ops.write_text_file(self.test_txt_file, content)
        result = self.file_ops.read_text_file(self.test_txt_file)
        self.assertEqual(content, result)
    
    def test_append_text_file(self):
        """Test appending to text file"""
        self.file_ops.write_text_file(self.test_txt_file, "Line 1\n")
        self.file_ops.append_text_file(self.test_txt_file, "Line 2\n")
        result = self.file_ops.read_text_file(self.test_txt_file)
        self.assertEqual("Line 1\nLine 2\n", result)
    
    def test_write_and_read_json_file(self):
        """Test writing and reading JSON files"""
        data = {"name": "Test", "value": 123}
        self.file_ops.write_json_file(self.test_json_file, data)
        result = self.file_ops.read_json_file(self.test_json_file)
        self.assertEqual(data, result)
    
    def test_file_exists(self):
        """Test file existence check"""
        self.assertFalse(self.file_ops.file_exists(self.test_txt_file))
        self.file_ops.write_text_file(self.test_txt_file, "test")
        self.assertTrue(self.file_ops.file_exists(self.test_txt_file))


if __name__ == '__main__':
    unittest.main()
