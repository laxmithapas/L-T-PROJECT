"""
Converter Module
Contains functions to convert data types and currency units.
"""


def string_to_float(value):
    """
    Convert string to float.
    
    Args:
        value: Value to convert (can be str, int, or float)
        
    Returns:
        float: Converted float value
        
    Raises:
        ValueError: If conversion fails
    """
    if isinstance(value, (int, float)):
        return float(value)
    
    if isinstance(value, str):
        # Remove any commas or currency symbols
        cleaned = value.replace(',', '').replace('$', '').replace('₹', '').strip()
        return float(cleaned)
    
    raise ValueError(f"Cannot convert {type(value)} to float")


def usd_to_inr(usd_amount):
    """
    Convert USD to INR (Indian Rupees).
    Exchange rate: 1 USD = 83.5 INR (approximate)
    
    Args:
        usd_amount (float): Amount in USD
        
    Returns:
        float: Amount in INR
    """
    exchange_rate = 83.5
    return usd_amount * exchange_rate


def eur_to_inr(eur_amount):
    """
    Convert EUR to INR (Indian Rupees).
    Exchange rate: 1 EUR = 90.2 INR (approximate)
    
    Args:
        eur_amount (float): Amount in EUR
        
    Returns:
        float: Amount in INR
    """
    exchange_rate = 90.2
    return eur_amount * exchange_rate


def gbp_to_inr(gbp_amount):
    """
    Convert GBP to INR (Indian Rupees).
    Exchange rate: 1 GBP = 105.8 INR (approximate)
    
    Args:
        gbp_amount (float): Amount in GBP
        
    Returns:
        float: Amount in INR
    """
    exchange_rate = 105.8
    return gbp_amount * exchange_rate


def convert_to_inr(amount, currency):
    """
    Convert any currency to INR.
    
    Args:
        amount (float): Amount to convert
        currency (str): Source currency code (USD, EUR, GBP, INR)
        
    Returns:
        float: Amount in INR
        
    Raises:
        ValueError: If currency is not supported
    """
    currency = currency.upper().strip()
    
    if currency == 'INR':
        return amount
    elif currency == 'USD':
        return usd_to_inr(amount)
    elif currency == 'EUR':
        return eur_to_inr(amount)
    elif currency == 'GBP':
        return gbp_to_inr(amount)
    else:
        raise ValueError(f"Unsupported currency: {currency}")


def format_currency(amount, currency='INR'):
    """
    Format amount with currency symbol.
    
    Args:
        amount (float): Amount to format
        currency (str): Currency code
        
    Returns:
        str: Formatted currency string
    """
    currency = currency.upper().strip()
    
    if currency == 'INR':
        return f"₹{amount:,.2f}"
    elif currency == 'USD':
        return f"${amount:,.2f}"
    elif currency == 'EUR':
        return f"€{amount:,.2f}"
    elif currency == 'GBP':
        return f"£{amount:,.2f}"
    else:
        return f"{amount:,.2f} {currency}"

