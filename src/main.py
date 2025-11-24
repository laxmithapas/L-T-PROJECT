"""
Main Module
Entry point for Employee Salary Processing System.
Orchestrates reading data, validation, conversion, computation, and writing output.
"""

import csv
import os
import sys
from pathlib import Path

# Add src directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from validator import validate_employee_record
from converter import string_to_float, convert_to_inr
from computation import calculate_all_deductions


def read_employee_data(csv_path):
    """
    Read employee data from CSV file.
    
    Args:
        csv_path (str): Path to the input CSV file
        
    Returns:
        list: List of dictionaries containing employee records
        
    Raises:
        FileNotFoundError: If CSV file doesn't exist
        Exception: For other file reading errors
    """
    employees = []
    
    try:
        with open(csv_path, 'r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            
            for row_num, row in enumerate(reader, start=2):  # Start at 2 (row 1 is header)
                try:
                    # Clean the row data
                    employee = {
                        'emp_id': row.get('emp_id', '').strip(),
                        'name': row.get('name', '').strip(),
                        'email': row.get('email', '').strip(),
                        'department': row.get('department', '').strip(),
                        'salary': row.get('salary', '').strip(),
                        'currency': row.get('currency', '').strip()
                    }
                    employees.append(employee)
                except Exception as e:
                    print(f"Warning: Error processing row {row_num}: {e}")
                    continue
        
        print(f"Successfully read {len(employees)} employee records from {csv_path}")
        return employees
        
    except FileNotFoundError:
        raise FileNotFoundError(f"Error: Input file '{csv_path}' not found.")
    except Exception as e:
        raise Exception(f"Error reading CSV file: {e}")


def process_employee_data(employees):
    """
    Process employee data: validate, convert, and calculate.
    
    Args:
        employees (list): List of employee dictionaries
        
    Returns:
        list: List of processed employee dictionaries with calculations
    """
    processed_employees = []
    invalid_count = 0
    
    for emp in employees:
        try:
            # Validate employee record
            is_valid, error_msg = validate_employee_record(emp)
            
            if not is_valid:
                print(f"Warning: Invalid record for Employee ID {emp.get('emp_id', 'N/A')}: {error_msg}")
                invalid_count += 1
                continue
            
            # Convert salary to float
            salary_float = string_to_float(emp['salary'])
            
            # Convert currency to INR
            salary_inr = convert_to_inr(salary_float, emp['currency'])
            
            # Calculate deductions and net salary
            deductions = calculate_all_deductions(salary_inr)
            
            # Create processed record
            processed_emp = {
                'emp_id': emp['emp_id'],
                'name': emp['name'],
                'email': emp['email'],
                'department': emp['department'],
                'gross_salary_inr': salary_inr,
                'original_salary': salary_float,
                'original_currency': emp['currency'],
                'tax': deductions['tax'],
                'pf': deductions['pf'],
                'net_salary': deductions['net_salary']
            }
            
            processed_employees.append(processed_emp)
            
        except ValueError as e:
            print(f"Warning: Conversion error for Employee ID {emp.get('emp_id', 'N/A')}: {e}")
            invalid_count += 1
            continue
        except Exception as e:
            print(f"Warning: Processing error for Employee ID {emp.get('emp_id', 'N/A')}: {e}")
            invalid_count += 1
            continue
    
    if invalid_count > 0:
        print(f"\nTotal invalid records skipped: {invalid_count}")
    
    print(f"Successfully processed {len(processed_employees)} employee records")
    return processed_employees


def write_results(processed_employees, output_path):
    """
    Write processed employee data to output CSV file.
    
    Args:
        processed_employees (list): List of processed employee dictionaries
        output_path (str): Path to the output CSV file
        
    Raises:
        Exception: For file writing errors
    """
    if not processed_employees:
        print("Warning: No processed employees to write.")
        return
    
    try:
        # Ensure output directory exists
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        fieldnames = [
            'emp_id', 'name', 'email', 'department',
            'original_salary', 'original_currency', 'gross_salary_inr',
            'tax', 'pf', 'net_salary'
        ]
        
        with open(output_path, 'w', newline='', encoding='utf-8') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            
            for emp in processed_employees:
                writer.writerow({
                    'emp_id': emp['emp_id'],
                    'name': emp['name'],
                    'email': emp['email'],
                    'department': emp['department'],
                    'original_salary': emp['original_salary'],
                    'original_currency': emp['original_currency'],
                    'gross_salary_inr': round(emp['gross_salary_inr'], 2),
                    'tax': emp['tax'],
                    'pf': emp['pf'],
                    'net_salary': emp['net_salary']
                })
        
        print(f"Successfully wrote {len(processed_employees)} records to {output_path}")
        
    except Exception as e:
        raise Exception(f"Error writing output file: {e}")


def main():
    """
    Main function to orchestrate the employee salary processing system.
    """
    try:
        # Get project root directory (parent of src)
        project_root = Path(__file__).parent.parent
        data_dir = project_root / 'data'
        output_dir = project_root / 'output'
        
        input_file = data_dir / 'employees.csv'
        output_file = output_dir / 'results.csv'
        
        print("=" * 60)
        print("Employee Salary Processing System")
        print("=" * 60)
        print(f"\nInput file: {input_file}")
        print(f"Output file: {output_file}\n")
        
        # Step 1: Read employee data
        print("Step 1: Reading employee data...")
        employees = read_employee_data(str(input_file))
        
        if not employees:
            print("Error: No employee data found in input file.")
            return
        
        # Step 2: Process employee data
        print("\nStep 2: Processing employee data...")
        processed_employees = process_employee_data(employees)
        
        if not processed_employees:
            print("Error: No valid employee records to process.")
            return
        
        # Step 3: Write results
        print("\nStep 3: Writing results...")
        write_results(processed_employees, str(output_file))
        
        # Summary
        print("\n" + "=" * 60)
        print("Processing Complete!")
        print("=" * 60)
        print(f"Total records processed: {len(processed_employees)}")
        print(f"Results saved to: {output_file}")
        
    except FileNotFoundError as e:
        print(f"\nError: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"\nError: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()

