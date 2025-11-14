"""
Utils Module
Utility functions for data processing and validation
"""
from datetime import datetime


def validate_name(name):
    """
    Validate a name (non-empty string)
    
    Args:
        name (str): Name to validate
        
    Returns:
        bool: True if valid
    """
    return isinstance(name, str) and len(name.strip()) > 0


def validate_grade(grade):
    """
    Validate a grade (number between 0 and 10)
    
    Args:
        grade: Grade to validate
        
    Returns:
        bool: True if valid
    """
    try:
        grade_float = float(grade)
        return 0 <= grade_float <= 10
    except (ValueError, TypeError):
        return False


def calculate_average(grades):
    """
    Calculate average of a list of grades
    
    Args:
        grades (list): List of numeric grades
        
    Returns:
        float: Average grade or 0 if list is empty
    """
    if not grades:
        return 0.0
    try:
        numeric_grades = [float(g) for g in grades]
        return sum(numeric_grades) / len(numeric_grades)
    except (ValueError, TypeError):
        return 0.0


def format_student_info(student_id, name, grade):
    """
    Format student information as a string
    
    Args:
        student_id (str): Student ID
        name (str): Student name
        grade (float): Student grade
        
    Returns:
        str: Formatted student information
    """
    return f"ID: {student_id} | Nome: {name} | Nota: {grade:.2f}"


def get_status(grade):
    """
    Get student status based on grade
    
    Args:
        grade (float): Student grade
        
    Returns:
        str: Status (Aprovado/Reprovado)
    """
    return "Aprovado" if grade >= 6.0 else "Reprovado"


def search_students(students, query):
    """
    Search for students by name or ID
    
    Args:
        students (dict): Dictionary of students
        query (str): Search query
        
    Returns:
        dict: Matching students
    """
    if not query:
        return students
    
    query_lower = query.lower()
    results = {}
    
    for student_id, student_data in students.items():
        if (query_lower in student_id.lower() or 
            query_lower in student_data.get('name', '').lower()):
            results[student_id] = student_data
    
    return results


def sort_students_by_grade(students, reverse=True):
    """
    Sort students by grade
    
    Args:
        students (dict): Dictionary of students
        reverse (bool): If True, sort descending
        
    Returns:
        list: List of tuples (student_id, student_data) sorted by grade
    """
    return sorted(students.items(), 
                  key=lambda x: x[1].get('grade', 0), 
                  reverse=reverse)


def get_current_timestamp():
    """
    Get current timestamp as formatted string
    
    Returns:
        str: Current timestamp
    """
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
