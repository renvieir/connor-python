"""
Unit Tests for utils module
"""
import unittest
from src import utils


class TestUtils(unittest.TestCase):
    """Test cases for utility functions"""
    
    def test_validate_name(self):
        """Test name validation"""
        self.assertTrue(utils.validate_name("John Doe"))
        self.assertFalse(utils.validate_name(""))
        self.assertFalse(utils.validate_name("   "))
        self.assertFalse(utils.validate_name(123))
    
    def test_validate_grade(self):
        """Test grade validation"""
        self.assertTrue(utils.validate_grade(5.5))
        self.assertTrue(utils.validate_grade("7.5"))
        self.assertTrue(utils.validate_grade(0))
        self.assertTrue(utils.validate_grade(10))
        self.assertFalse(utils.validate_grade(-1))
        self.assertFalse(utils.validate_grade(11))
        self.assertFalse(utils.validate_grade("invalid"))
    
    def test_calculate_average(self):
        """Test average calculation"""
        self.assertEqual(utils.calculate_average([8, 9, 10]), 9.0)
        self.assertEqual(utils.calculate_average([5.5, 7.5]), 6.5)
        self.assertEqual(utils.calculate_average([]), 0.0)
    
    def test_get_status(self):
        """Test status determination"""
        self.assertEqual(utils.get_status(7.0), "Aprovado")
        self.assertEqual(utils.get_status(6.0), "Aprovado")
        self.assertEqual(utils.get_status(5.9), "Reprovado")
        self.assertEqual(utils.get_status(10.0), "Aprovado")
    
    def test_search_students(self):
        """Test student search"""
        students = {
            "001": {"name": "João Silva", "grade": 8.5},
            "002": {"name": "Maria Santos", "grade": 9.0}
        }
        
        # Search by name
        result = utils.search_students(students, "joão")
        self.assertEqual(len(result), 1)
        self.assertIn("001", result)
        
        # Search by ID
        result = utils.search_students(students, "002")
        self.assertEqual(len(result), 1)
        self.assertIn("002", result)
        
        # Empty search returns all
        result = utils.search_students(students, "")
        self.assertEqual(len(result), 2)
    
    def test_sort_students_by_grade(self):
        """Test sorting students by grade"""
        students = {
            "001": {"name": "João", "grade": 7.0},
            "002": {"name": "Maria", "grade": 9.0},
            "003": {"name": "Pedro", "grade": 5.0}
        }
        
        # Sort descending (default)
        sorted_desc = utils.sort_students_by_grade(students)
        self.assertEqual(sorted_desc[0][0], "002")  # Maria (9.0)
        self.assertEqual(sorted_desc[2][0], "003")  # Pedro (5.0)
        
        # Sort ascending
        sorted_asc = utils.sort_students_by_grade(students, reverse=False)
        self.assertEqual(sorted_asc[0][0], "003")  # Pedro (5.0)
        self.assertEqual(sorted_asc[2][0], "002")  # Maria (9.0)


if __name__ == '__main__':
    unittest.main()
