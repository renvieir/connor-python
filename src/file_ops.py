"""
File Operations Module
Handles reading and writing data to files using OOP approach
"""
import json
import os


class FileOperations:
    """Class for handling file operations"""
    
    def __init__(self, base_directory=None):
        """
        Initialize FileOperations
        
        Args:
            base_directory (str, optional): Base directory for file operations
        """
        self.base_directory = base_directory or os.getcwd()
    
    def read_text_file(self, filepath):
        """
        Read content from a text file
        
        Args:
            filepath (str): Path to the file
            
        Returns:
            str: Content of the file or empty string if file doesn't exist
        """
        try:
            full_path = self._get_full_path(filepath)
            with open(full_path, 'r', encoding='utf-8') as file:
                content = file.read()
            return content
        except FileNotFoundError:
            return ""
        except Exception as e:
            raise Exception(f"Error reading file: {str(e)}")
    
    def write_text_file(self, filepath, content):
        """
        Write content to a text file
        
        Args:
            filepath (str): Path to the file
            content (str): Content to write
            
        Returns:
            bool: True if successful
        """
        try:
            full_path = self._get_full_path(filepath)
            with open(full_path, 'w', encoding='utf-8') as file:
                file.write(content)
            return True
        except Exception as e:
            raise Exception(f"Error writing file: {str(e)}")
    
    def append_text_file(self, filepath, content):
        """
        Append content to a text file
        
        Args:
            filepath (str): Path to the file
            content (str): Content to append
            
        Returns:
            bool: True if successful
        """
        try:
            full_path = self._get_full_path(filepath)
            with open(full_path, 'a', encoding='utf-8') as file:
                file.write(content)
            return True
        except Exception as e:
            raise Exception(f"Error appending to file: {str(e)}")
    
    def read_json_file(self, filepath):
        """
        Read data from a JSON file
        
        Args:
            filepath (str): Path to the JSON file
            
        Returns:
            dict or list: Data from JSON file or empty dict if file doesn't exist
        """
        try:
            full_path = self._get_full_path(filepath)
            if not os.path.exists(full_path):
                return {}
            with open(full_path, 'r', encoding='utf-8') as file:
                data = json.load(file)
            return data
        except json.JSONDecodeError:
            return {}
        except Exception as e:
            raise Exception(f"Error reading JSON file: {str(e)}")
    
    def write_json_file(self, filepath, data):
        """
        Write data to a JSON file
        
        Args:
            filepath (str): Path to the JSON file
            data (dict or list): Data to write
            
        Returns:
            bool: True if successful
        """
        try:
            full_path = self._get_full_path(filepath)
            with open(full_path, 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
            return True
        except Exception as e:
            raise Exception(f"Error writing JSON file: {str(e)}")
    
    def file_exists(self, filepath):
        """
        Check if a file exists
        
        Args:
            filepath (str): Path to check
            
        Returns:
            bool: True if file exists
        """
        full_path = self._get_full_path(filepath)
        return os.path.exists(full_path)
    
    def _get_full_path(self, filepath):
        """
        Get full path for a file
        
        Args:
            filepath (str): Relative or absolute file path
            
        Returns:
            str: Full absolute path
        """
        if os.path.isabs(filepath):
            return filepath
        return os.path.join(self.base_directory, filepath)
