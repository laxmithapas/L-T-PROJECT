# Employee Salary Processing System

A Python-based system for processing employee salary data with validation, currency conversion, tax calculations, and comprehensive reporting.

## Project Overview

This system demonstrates key programming concepts including:
- **Modular Programming**: Code organized into separate modules with specific responsibilities
- **File Handling**: Reading from and writing to CSV files
- **Data Validation**: Comprehensive validation of employee records
- **Data Processing**: Currency conversion and salary calculations

## Features

- ✅ Read employee data from CSV files
- ✅ Validate employee records (ID, name, email, salary, currency)
- ✅ Convert multiple currencies (USD, EUR, GBP) to INR
- ✅ Calculate income tax based on Indian tax slabs
- ✅ Calculate Provident Fund (PF) contributions
- ✅ Compute net salary after deductions
- ✅ Generate processed results in CSV format
- ✅ Comprehensive error handling

## Project Structure

```
project_root/
├── data/
│   └── employees.csv          # Input file with employee data
├── output/
│   └── results.csv            # Output file with processed results
├── src/
│   ├── main.py                # Entry point - orchestrates the system
│   ├── validator.py           # Data validation functions
│   ├── converter.py           # Data type and currency conversion
│   └── computation.py         # Tax, PF, and net salary calculations
└── README.md                  # This file
```

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only Python standard library)

## Installation

1. Clone or download this project to your local machine
2. Ensure Python 3.6+ is installed on your system
3. No additional packages need to be installed

## Usage

### Running the System

1. Navigate to the project root directory:
   ```bash
   cd "path/to/project_root"
   ```

2. Run the main script:
   ```bash
   python src/main.py
   ```

   Or on some systems:
   ```bash
   python3 src/main.py
   ```

### Input File Format

The input CSV file (`data/employees.csv`) should have the following columns:

- `emp_id`: Employee ID (unique identifier)
- `name`: Employee full name
- `email`: Valid email address
- `department`: Department name
- `salary`: Gross salary amount (numeric)
- `currency`: Currency code (USD, EUR, GBP, or INR)

**Example:**
```csv
emp_id,name,email,department,salary,currency
EMP001,John Smith,john.smith@company.com,Engineering,75000,USD
EMP002,Priya Sharma,priya.sharma@company.com,Marketing,850000,INR
```

### Output File Format

The output CSV file (`output/results.csv`) contains:

- All original employee information
- `original_salary`: Original salary amount
- `original_currency`: Original currency code
- `gross_salary_inr`: Salary converted to INR
- `tax`: Calculated income tax (INR)
- `pf`: Provident Fund contribution (INR)
- `net_salary`: Net salary after deductions (INR)

## Module Descriptions

### main.py
The entry point that orchestrates the entire process:
- Reads employee data from CSV
- Calls validation, conversion, and computation modules
- Writes processed results to output CSV
- Handles errors and provides user feedback

### validator.py
Contains validation functions:
- `validate_email()`: Validates email format using regex
- `validate_salary()`: Ensures salary is a positive number
- `validate_employee_id()`: Validates employee ID is not empty
- `validate_name()`: Validates employee name
- `validate_department()`: Validates department name
- `validate_currency()`: Validates currency code format
- `validate_employee_record()`: Validates complete employee record

### converter.py
Handles data type and currency conversions:
- `string_to_float()`: Converts string to float
- `convert_to_inr()`: Converts USD, EUR, GBP to INR
- `usd_to_inr()`, `eur_to_inr()`, `gbp_to_inr()`: Specific currency conversions
- `format_currency()`: Formats amounts with currency symbols

### computation.py
Performs salary calculations:
- `calculate_tax()`: Calculates income tax based on Indian tax slabs
- `calculate_pf()`: Calculates Provident Fund (12% default)
- `calculate_net_salary()`: Computes net salary after deductions
- `calculate_all_deductions()`: Calculates all deductions at once

## Tax Calculation Details

The system uses Indian income tax slabs (FY 2024-25):

- **Up to ₹2,50,000**: 0% tax
- **₹2,50,001 to ₹5,00,000**: 5% tax
- **₹5,00,001 to ₹10,00,000**: 20% tax
- **Above ₹10,00,000**: 30% tax

## Currency Exchange Rates

Current exchange rates (approximate):
- 1 USD = 83.5 INR
- 1 EUR = 90.2 INR
- 1 GBP = 105.8 INR

*Note: These are approximate rates. Update in `converter.py` for current rates.*

## Error Handling

The system includes comprehensive error handling:
- File not found errors
- Invalid data format errors
- Missing required fields
- Invalid email formats
- Invalid currency codes
- Negative or zero salary values

Invalid records are skipped with warning messages, and processing continues for valid records.

## Example Output

After running the system, you'll see output like:

```
============================================================
Employee Salary Processing System
============================================================

Input file: data/employees.csv
Output file: output/results.csv

Step 1: Reading employee data...
Successfully read 15 employee records from data/employees.csv

Step 2: Processing employee data...
Successfully processed 15 employee records

Step 3: Writing results...
Successfully wrote 15 records to output/results.csv

============================================================
Processing Complete!
============================================================
Total records processed: 15
Results saved to: output/results.csv
```

## Code Standards

- Follows PEP-8 Python style guidelines
- Comprehensive docstrings for all functions
- Try-except blocks for error handling
- Modular design with single responsibility principle
- Clear variable and function naming

## Troubleshooting

### Common Issues

1. **FileNotFoundError**: Ensure `data/employees.csv` exists in the correct location
2. **PermissionError**: Check file permissions for reading input and writing output
3. **Invalid Data**: Review the validation messages to identify problematic records
4. **Import Errors**: Ensure you're running from the project root directory

### Debugging Tips

- Check the console output for warning messages about invalid records
- Verify the CSV file format matches the expected structure
- Ensure all required columns are present in the input file

## Future Enhancements

Potential improvements:
- Support for additional currencies
- Configurable tax slabs
- Database integration
- Web interface
- Graphical reports
- Email notifications

## Author

Created as part of L&T Technical Training - Final Year Engineering Project

## License

This project is for educational purposes.

---

**Note**: This system is designed for educational demonstration of modular programming, file handling, and data validation concepts.

