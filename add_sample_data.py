"""
Sample Data Generator for Blood Donation Tracker
Run this script to populate the database with sample donors and requests for testing.
Usage: python add_sample_data.py
"""

import sqlite3
from datetime import datetime, timedelta
import random

DATABASE = 'blood_donation.db'

# Sample data
BLOOD_GROUPS = ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']

FIRST_NAMES = [
    'James', 'Mary', 'John', 'Patricia', 'Robert', 'Jennifer', 'Michael', 'Linda',
    'William', 'Elizabeth', 'David', 'Barbara', 'Richard', 'Susan', 'Joseph', 'Jessica',
    'Thomas', 'Sarah', 'Christopher', 'Karen', 'Daniel', 'Nancy', 'Matthew', 'Lisa'
]

LAST_NAMES = [
    'Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis',
    'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Gonzalez', 'Wilson', 'Anderson', 'Thomas'
]

CITIES = [
    'New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia',
    'San Antonio', 'San Diego', 'Dallas', 'San Jose', 'Austin', 'Jacksonville',
    'Fort Worth', 'Columbus', 'Charlotte', 'San Francisco', 'Indianapolis', 'Seattle'
]

STATES = ['NY', 'CA', 'IL', 'TX', 'AZ', 'PA', 'TX', 'CA', 'TX', 'CA', 'TX', 'FL', 'TX', 'OH', 'NC', 'CA', 'IN', 'WA']

HOSPITALS = [
    'City General Hospital', 'St. Mary\'s Medical Center', 'Memorial Hospital',
    'Central Hospital', 'Community Medical Center', 'University Hospital',
    'Regional Medical Center', 'Sacred Heart Hospital', 'Mercy Hospital',
    'Veterans Memorial Hospital'
]

def generate_phone():
    """Generate a random 10-digit phone number"""
    return f"{random.randint(200, 999)}-{random.randint(200, 999)}-{random.randint(1000, 9999)}"

def generate_email(first_name, last_name):
    """Generate an email address"""
    domains = ['gmail.com', 'yahoo.com', 'outlook.com', 'hotmail.com']
    return f"{first_name.lower()}.{last_name.lower()}@{random.choice(domains)}"

def add_sample_donors(count=50):
    """Add sample donors to the database"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    print(f"Adding {count} sample donors...")
    
    for i in range(count):
        first_name = random.choice(FIRST_NAMES)
        last_name = random.choice(LAST_NAMES)
        full_name = f"{first_name} {last_name}"
        blood_group = random.choice(BLOOD_GROUPS)
        age = random.randint(18, 65)
        weight = round(random.uniform(50, 100), 1)
        phone = generate_phone()
        email = generate_email(first_name, last_name)
        city_index = random.randint(0, len(CITIES) - 1)
        city = CITIES[city_index]
        state = STATES[city_index]
        address = f"{random.randint(100, 9999)} {random.choice(['Main', 'Oak', 'Pine', 'Maple', 'Cedar'])} St"
        available = random.choice([True, True, True, False])  # 75% available
        
        # Some donors have donation history
        last_donation = None
        if random.random() > 0.5:
            days_ago = random.randint(30, 180)
            last_donation = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d')
        
        registration_date = (datetime.now() - timedelta(days=random.randint(0, 365))).strftime('%Y-%m-%d %H:%M:%S')
        
        cursor.execute('''
            INSERT INTO donors (
                full_name, blood_group, age, weight, phone, email,
                address, city, state, last_donation_date, available, registration_date
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (full_name, blood_group, age, weight, phone, email, address, city, state, 
              last_donation, available, registration_date))
    
    conn.commit()
    conn.close()
    print(f"✓ Successfully added {count} sample donors!")

def add_sample_requests(count=20):
    """Add sample blood requests to the database"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    print(f"Adding {count} sample blood requests...")
    
    urgency_levels = ['emergency', 'urgent', 'routine']
    statuses = ['pending', 'fulfilled', 'cancelled']
    
    for i in range(count):
        first_name = random.choice(FIRST_NAMES)
        last_name = random.choice(LAST_NAMES)
        patient_name = f"{first_name} {last_name}"
        blood_group = random.choice(BLOOD_GROUPS)
        units_required = random.randint(1, 5)
        city_index = random.randint(0, len(CITIES) - 1)
        hospital_name = random.choice(HOSPITALS)
        contact_person = f"{random.choice(FIRST_NAMES)} {random.choice(LAST_NAMES)}"
        phone = generate_phone()
        email = generate_email(first_name, last_name)
        urgency = random.choice(urgency_levels)
        city = CITIES[city_index]
        
        # Most requests are recent, some are older
        days_ago = random.randint(0, 60)
        request_date = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d %H:%M:%S')
        
        # Older requests more likely to be fulfilled
        if days_ago > 7:
            status = random.choices(statuses, weights=[0.2, 0.7, 0.1])[0]
        else:
            status = random.choices(statuses, weights=[0.7, 0.2, 0.1])[0]
        
        notes = random.choice([
            'Urgent surgery scheduled',
            'Accident victim',
            'Scheduled surgery',
            'Cancer treatment',
            'Anemia treatment',
            'Emergency case',
            ''
        ])
        
        cursor.execute('''
            INSERT INTO blood_requests (
                patient_name, blood_group, units_required, hospital_name,
                contact_person, phone, email, urgency, city, request_date, status, notes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (patient_name, blood_group, units_required, hospital_name, contact_person,
              phone, email, urgency, city, request_date, status, notes))
    
    conn.commit()
    conn.close()
    print(f"✓ Successfully added {count} sample blood requests!")

def add_sample_donations(count=15):
    """Add sample donation records"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    print(f"Adding {count} sample donation records...")
    
    # Get some donor and request IDs
    donors = cursor.execute('SELECT id FROM donors LIMIT 20').fetchall()
    requests = cursor.execute('SELECT id FROM blood_requests WHERE status = "fulfilled" LIMIT 15').fetchall()
    
    if not donors or not requests:
        print("⚠ Not enough donors or fulfilled requests to create donation records")
        conn.close()
        return
    
    for i in range(min(count, len(requests))):
        donor_id = random.choice(donors)[0]
        request_id = requests[i][0] if i < len(requests) else None
        days_ago = random.randint(1, 90)
        donation_date = (datetime.now() - timedelta(days=days_ago)).strftime('%Y-%m-%d %H:%M:%S')
        units_donated = round(random.uniform(0.5, 2.0), 1)
        notes = random.choice(['Successful donation', 'No complications', 'Donor felt fine', ''])
        
        cursor.execute('''
            INSERT INTO donations (donor_id, request_id, donation_date, units_donated, notes)
            VALUES (?, ?, ?, ?, ?)
        ''', (donor_id, request_id, donation_date, units_donated, notes))
    
    conn.commit()
    conn.close()
    print(f"✓ Successfully added {count} sample donation records!")

def main():
    """Main function to add all sample data"""
    print("=" * 60)
    print("Blood Donation Tracker - Sample Data Generator")
    print("=" * 60)
    print()
    
    # Check if database exists
    try:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        
        # Check if tables exist
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        
        if not tables:
            print("⚠ Database tables not found!")
            print("Please run the application first to create the database.")
            conn.close()
            return
        
        conn.close()
        
        # Add sample data
        add_sample_donors(50)
        add_sample_requests(20)
        add_sample_donations(15)
        
        print()
        print("=" * 60)
        print("✓ Sample data added successfully!")
        print("=" * 60)
        print()
        print("You can now:")
        print("1. Run the application: python app.py")
        print("2. View the Dashboard to see statistics")
        print("3. Search for donors by blood group")
        print("4. View all donors and requests")
        print()
        
    except Exception as e:
        print(f"✗ Error: {e}")
        print("Please make sure the database exists and is accessible.")

if __name__ == "__main__":
    main()
