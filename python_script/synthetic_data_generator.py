import random
from faker import Faker
import pandas as pd
import numpy as np
import datetime

# Initialize Faker
fake = Faker()

# Function to generate a valid customer name based on the rules
def generate_customer_name():
    # Rule 8: If no account name is known, report "Unknown"
    if random.choice([True, False]):  # Randomly decide if the name is "Unknown"
        return "Unknown"
    
    # Rule 7: Add special cases like "Estate of" or "In trust"
    special_case = random.choice(["", "(Estate of)", "(In trust)"])
    
    # Rule 6: Surname must appear first, followed by given names or initials
    surname = fake.last_name()
    while len(surname) < 2:  # Ensure surname is at least 2 characters
        surname = fake.last_name()
    
    given_name = fake.first_name()
    middle_name = fake.first_name()[:10] if random.choice([True, False]) else ""  # Middle name max length 10 chars
    if middle_name:
        full_name = f"{surname}, {given_name} {middle_name} {special_case}".strip()
    else:
        full_name = f"{surname}, {given_name} {special_case}".strip()
    
    # Rule 7 (Business account): Full name with no commas
    if random.choice([True, False]):  # Randomly decide if it's a business account
        full_name = fake.company()
    
    # Ensure the name is alphanumeric and max length 50 chars
    full_name = ''.join(filter(str.isalnum, full_name))[:50]
    return full_name

# Function to generate a valid payee name based on the rules
def generate_additional_account_holder_name():
    # Rule 1: Optional field - Allow NULL/BLANK data
    if random.choice([True, False]):  # Randomly decide if the field is blank
        return ""
    
    # Rule 6: Surname comes first, followed by given name or initials
    surname = fake.last_name()
    while len(surname) < 2:  # Ensure surname is at least 2 characters
        surname = fake.last_name()
    
    given_name = fake.first_name()
    middle_name = fake.first_name()[:10] if random.choice([True, False]) else ""  # Middle name max length 10 chars
    if middle_name:
        full_name = f"{surname}, {given_name} {middle_name}".strip()
    else:
        full_name = f"{surname}, {given_name}".strip()
    
    # Ensure the name is alphanumeric and max length 50 chars
    full_name = ''.join(filter(str.isalnum, full_name))[:50]
    return full_name

# Function to generate a valid payee name based on the rules
def generate_payee_name():
    # Rule 1: Conditional field - Allow NULL/BLANK data
    if random.choice([True, False]):  # Randomly decide if the field is blank
        return ""
    
    # Rule 5: Surname must appear first for individuals, followed by given names or initials or company name
    surname = fake.last_name()
    while len(surname) < 2:  # Ensure surname is at least 2 characters
        surname = fake.last_name()
    
    # Generate given name or initials
    given_name = fake.first_name()
    initials = f"{given_name[0]}." if random.choice([True, False]) else given_name
    
    # Randomly decide if it's a company name
    if random.choice([True, False]):
        full_name = f"{surname} {fake.company()}"
    else:
        full_name = f"{surname} {initials}"
    
    # Ensure the name is alphanumeric and max length 30 chars
    full_name = ''.join(filter(str.isalnum, full_name.replace(" ", "")))[:30]
    return full_name

# Function to generate a valid joint account relationship based on the rules
def generate_joint_acc_rel(balance_type, additional_acct_hldr_name):
    # Rule 1: Conditional field - Allow NULL/BLANK data
    if balance_type not in ["2", "6"] or not additional_acct_hldr_name.strip():
        return ""  # Leave blank if conditions are not met

    # Rule 2: Contents are restricted to specific values
    valid_values = ["AN", "OR", "JS"]

    # Rule 3: Max Length - 2 Chars (already ensured by valid values)n 
    # Rule 4: Mandatory if Balance Type is 2 or 6 and <AdditionalAccountHolders> field is populated
    return random.choice(valid_values)

# Function to generate a valid account number based on the rules
def generate_account_num(balance_type):
    # Rule 1: Mandatory Field - Always generate a value
    # Rule 2: Alphanumeric
    # Rule 3: Max Length - 17 Chars
    # Rule 4: Instrument number for specific balance types (1, 5, 9)
    if balance_type in ["1", "5", "9"]:
        # Generate an instrument number in the format "R-XXXXXXXXXX"
        instrument_number = f"R-{random.randint(1000000000, 9999999999)}"
        return instrument_number[:17]  # Ensure max length is 17 chars
    else:
        # Generate a generic alphanumeric account number
        account_number = fake.bban()[:17]  # Ensure max length is 17 chars
        return account_number

# Function to generate a valid last transaction date based on the rules
def generate_last_transaction_date():
    # Rule 1: Mandatory Field - Always generate a value
    # Rule 2: Numeric
    # Rule 3: Max Length - 8 Chars
    # Rule 4: Must be a valid date with format YYYYMMDD
    # Rule 5: Date must be at least 10 years old
    start_date = datetime.date.today() - datetime.timedelta(days=365 * 10)  # At least 10 years old
    random_date = fake.date_between(start_date=start_date, end_date="today")
    return random_date.strftime("%Y%m%d")  # Format as YYYYMMDD

# Function to generate a valid balance type based on the rules
def generate_balance_type():
    # Rule 1: Mandatory Field - Always generate a value
    # Rule 2: Contents are Restricted
    # Rule 3: Max Length - 2 Chars
    # Rule 4: Only Numeric values 1-12 are accepted
    valid_values = [str(i) for i in range(1, 13)]  # Generate a list of valid values ["1", "2", ..., "12"]
    return random.choice(valid_values)

# Function to generate a valid province based on the rules
def generate_province(country):
    # Rule 1: Optional Field - Allow NULL/BLANK data
    if random.choice([True, False]):  # Randomly decide if the field is blank
        return None  # Return None to indicate the XML tag should be removed

    # Rule 2: Restricted
    # Rule 3: Max Length - 2 Chars
    # Rule 4: Valid Canadian province codes if country code is CA
    canadian_provinces = ["ON", "AB", "NL", "NT", "QC", "BC", "NS", "SK", "MB", "NU", "PE", "YT", "NB"]
    if country == "CA":
        return random.choice(canadian_provinces)

    # Rule 5: 2-digit state codes outside CA are accepted
    other_states = ["NY", "TX", "FL", "WA", "IL", "PA", "OH", "MI", "GA", "NC"]  # Add more as needed
    return random.choice(other_states)

# Function to generate a valid postal code based on the rules
def generate_postal(country):
    # Rule 1: Optional Field - Allow NULL/BLANK data
    if random.choice([True, False]):  # Randomly decide if the field is blank
        return None  # Return None to indicate the XML tag should be removed

    # Rule 2: Alphanumeric
    # Rule 3: Maximum length of 10 characters
    # Rule 4: Must follow the format "A1A 1A1" for Canadian postal codes
    if country == "CA":
        return fake.postalcode_in_province("ON")  # Generate a valid Canadian postal code

    # Rule 4: Invalid postal code format is rejected
    # For US, generate a valid ZIP code in the format "12345" or "12345-6789"
    if country == "US":
        return fake.zipcode()

    # If the country is neither CA nor US, return None
    return None
    
# Function to generate synthetic data
def generate_synthetic_data(num_records):
    data = []
    for _ in range(num_records):
        country = random.choice(["CA", "US"])  # Randomly choose between Canada and the US
        province = generate_province(country)  # Generate a valid province
        additional_acct_hldr_name = generate_additional_account_holder_name()
        balance_type = generate_balance_type()  # Generate a valid balance type
        joint_acc_rel = generate_joint_acc_rel(balance_type, additional_acct_hldr_name)
        account_num = generate_account_num(balance_type)
        last_transaction_date = generate_last_transaction_date()

        record = {
            "customer_name": generate_customer_name(),
            "additional_acct_hldr_name": generate_additional_account_holder_name(),
            "payee_name_2": generate_payee_name(),  
            "joint_acc_rel": joint_acc_rel,
            "account_num": account_num,
            "balance_type": balance_type,
            "last_transaction_date": last_transaction_date,
            "balance_amt_cad": round(random.uniform(100.0, 10000.0), 2),
            "address_line_1": fake.street_address(),
            "address_line_2": fake.secondary_address(),
            "city": fake.city(),
            "province": province,
            "postal": fake.postcode(),
            "country": country,
            "UCB_Derived": random.choice(["Yes", "No"]),
            "branch_num": fake.random_int(min=1, max=9999),
            "branch_addr_1": fake.street_address(),
            "branch_addr_2": fake.secondary_address(),
            "branch_city": fake.city(),
            "branch_province": fake.state(),
            "branch_postal_cd": fake.postcode(),
            "internal_cross_ref_data": fake.uuid4(),
            "customr_sin_bin": fake.ssn(),
            "customr_dob": fake.date_of_birth(minimum_age=18, maximum_age=90),
            "ori_currency_code": random.choice(["CAD", "USD", "EUR", "GBP"]),
            "balance_amt_currency_code": round(random.uniform(100.0, 10000.0), 2),
        }
        data.append(record)
    return data

# Generate synthetic data
num_records = 100  # Specify the number of records to generate
synthetic_data = generate_synthetic_data(num_records)

# Convert to a pandas DataFrame
df = pd.DataFrame(synthetic_data)

# Save to a CSV file
df.to_csv("synthetic_data.csv", index=False)

# Display the first few rows of the DataFrame
print(df.head())