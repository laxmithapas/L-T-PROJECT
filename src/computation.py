"""
Computation Module
Contains functions for salary calculations (Tax, PF, Net Salary).
"""


def calculate_tax(gross_salary):
    """
    Calculate income tax based on Indian tax slabs.
    
    Tax Slabs (for FY 2024-25):
    - Up to ₹2,50,000: 0%
    - ₹2,50,001 to ₹5,00,000: 5%
    - ₹5,00,001 to ₹10,00,000: 20%
    - Above ₹10,00,000: 30%
    
    Args:
        gross_salary (float): Gross salary in INR
        
    Returns:
        float: Tax amount in INR
    """
    tax = 0.0
    
    if gross_salary <= 250000:
        tax = 0
    elif gross_salary <= 500000:
        tax = (gross_salary - 250000) * 0.05
    elif gross_salary <= 1000000:
        tax = (250000 * 0.05) + ((gross_salary - 500000) * 0.20)
    else:
        tax = (250000 * 0.05) + (500000 * 0.20) + ((gross_salary - 1000000) * 0.30)
    
    return round(tax, 2)


def calculate_pf(gross_salary, pf_percentage=12.0):
    """
    Calculate Provident Fund (PF) contribution.
    Default is 12% of gross salary.
    
    Args:
        gross_salary (float): Gross salary in INR
        pf_percentage (float): PF percentage (default: 12.0)
        
    Returns:
        float: PF amount in INR
    """
    pf_amount = (gross_salary * pf_percentage) / 100
    return round(pf_amount, 2)


def calculate_net_salary(gross_salary, tax, pf):
    """
    Calculate net salary after deductions.
    
    Args:
        gross_salary (float): Gross salary in INR
        tax (float): Tax amount in INR
        pf (float): PF amount in INR
        
    Returns:
        float: Net salary in INR
    """
    net_salary = gross_salary - tax - pf
    return round(net_salary, 2)


def calculate_all_deductions(gross_salary, pf_percentage=12.0):
    """
    Calculate all deductions (Tax and PF) and net salary.
    
    Args:
        gross_salary (float): Gross salary in INR
        pf_percentage (float): PF percentage (default: 12.0)
        
    Returns:
        dict: Dictionary containing tax, pf, and net_salary
    """
    tax = calculate_tax(gross_salary)
    pf = calculate_pf(gross_salary, pf_percentage)
    net_salary = calculate_net_salary(gross_salary, tax, pf)
    
    return {
        'tax': tax,
        'pf': pf,
        'net_salary': net_salary
    }

