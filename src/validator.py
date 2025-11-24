"""
Validator Module
Contains functions to validate employee data.
"""

import re


def validate_email(email):
    """
    Validate email format.
    
    Args:
        email (str): Email address to validate
        
    Returns:
        bool: True if email is valid, False otherwise
    """
    if not email or not isinstance(email, str):
        return False
    
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email.strip()))


def validate_salary(salary):
    """
    Validate that salary is a positive number.
    
    Args:
        salary: Salary value to validate (can be str or numeric)
        
    Returns:
        bool: True if salary is valid, False otherwise
    """
    try:
        salary_float = float(salary)
        return salary_float > 0
    except (ValueError, TypeError):
        return False


def validate_employee_id(emp_id):
    """
    Validate employee ID is not empty.
    
    Args:
        emp_id: Employee ID to validate
        
    Returns:
        bool: True if employee ID is valid, False otherwise
    """
    if emp_id is None:
        return False
    return str(emp_id).strip() != ''


def validate_name(name):
    """
    Validate employee name is not empty.
    
    Args:
        name: Name to validate
        
    Returns:
        bool: True if name is valid, False otherwise
    """
    if not name or not isinstance(name, str):
        return False
    return len(name.strip()) > 0


def validate_department(dept):
    """
    Validate department is not empty.
    
    Args:
        dept: Department to validate
        
    Returns:
        bool: True if department is valid, False otherwise
    """
    if not dept or not isinstance(dept, str):
        return False
    return len(dept.strip()) > 0


def validate_currency(currency):
    """
    Validate currency code format (3-letter uppercase).
    
    Args:
        currency: Currency code to validate
        
    Returns:
        bool: True if currency is valid, False otherwise
    """
    if not currency or not isinstance(currency, str):
        return False
    currency = currency.strip().upper()
    return len(currency) == 3 and currency.isalpha()


def validate_employee_record(record):
    """
    Validate a complete employee record.
    
    Args:
        record (dict): Employee record with keys: emp_id, name, email,
                      department, salary, currency
        
    Returns:
        tuple: (bool, str) - (is_valid, error_message)
    """
    required_fields = ['emp_id', 'name', 'email', 'department', 'salary', 'currency']
    
    # Check all required fields are present
    for field in required_fields:
        if field not in record:
            return False, f"Missing required field: {field}"
    
    # Validate each field
    if not validate_employee_id(record['emp_id']):
        return False, f"Invalid employee ID: {record['emp_id']}"
    
    if not validate_name(record['name']):
        return False, f"Invalid name: {record['name']}"
    
    if not validate_email(record['email']):
        return False, f"Invalid email: {record['email']}"
    
    if not validate_department(record['department']):
        return False, f"Invalid department: {record['department']}"
    
    if not validate_salary(record['salary']):
        return False, f"Invalid salary: {record['salary']}"
    
    if not validate_currency(record['currency']):
        return False, f"Invalid currency: {record['currency']}"
    
    return True, "Valid"

