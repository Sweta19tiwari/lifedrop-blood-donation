from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
import sqlite3
from datetime import datetime
import os

app = Flask(__name__)
app.secret_key = 'your-secret-key-here-change-in-production'

DATABASE = 'blood_donation.db'

def get_db_connection():
    """Create a database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database with required tables"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Create donors table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS donors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            blood_group TEXT NOT NULL,
            age INTEGER NOT NULL,
            weight REAL NOT NULL,
            phone TEXT NOT NULL,
            email TEXT NOT NULL,
            address TEXT NOT NULL,
            city TEXT NOT NULL,
            state TEXT NOT NULL,
            last_donation_date TEXT,
            available BOOLEAN DEFAULT 1,
            registration_date TEXT NOT NULL
        )
    ''')
    
    # Create blood requests table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS blood_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT NOT NULL,
            blood_group TEXT NOT NULL,
            units_required INTEGER NOT NULL,
            hospital_name TEXT NOT NULL,
            contact_person TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT,
            urgency TEXT NOT NULL,
            city TEXT NOT NULL,
            request_date TEXT NOT NULL,
            status TEXT DEFAULT 'pending',
            notes TEXT
        )
    ''')
    
    # Create donations table (to track donation history)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS donations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            donor_id INTEGER NOT NULL,
            request_id INTEGER,
            donation_date TEXT NOT NULL,
            units_donated REAL NOT NULL,
            notes TEXT,
            FOREIGN KEY (donor_id) REFERENCES donors(id),
            FOREIGN KEY (request_id) REFERENCES blood_requests(id)
        )
    ''')
    
    conn.commit()
    conn.close()

# Initialize database when app starts
init_db()

@app.route('/')
def index():
    """Home page"""
    conn = get_db_connection()
    
    # Get statistics
    total_donors = conn.execute('SELECT COUNT(*) as count FROM donors').fetchone()['count']
    active_requests = conn.execute('SELECT COUNT(*) as count FROM blood_requests WHERE status = "pending"').fetchone()['count']
    total_donations = conn.execute('SELECT COUNT(*) as count FROM donations').fetchone()['count']
    
    # Get blood group distribution
    blood_groups = conn.execute('''
        SELECT blood_group, COUNT(*) as count 
        FROM donors 
        WHERE available = 1
        GROUP BY blood_group
        ORDER BY blood_group
    ''').fetchall()
    
    conn.close()
    
    return render_template('index.html', 
                         total_donors=total_donors,
                         active_requests=active_requests,
                         total_donations=total_donations,
                         blood_groups=blood_groups)

@app.route('/register', methods=['GET', 'POST'])
def register_donor():
    """Donor registration page"""
    if request.method == 'POST':
        try:
            data = request.form
            conn = get_db_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO donors (
                    full_name, blood_group, age, weight, phone, email, 
                    address, city, state, last_donation_date, registration_date
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                data['full_name'],
                data['blood_group'],
                int(data['age']),
                float(data['weight']),
                data['phone'],
                data['email'],
                data['address'],
                data['city'],
                data['state'],
                data.get('last_donation_date', None),
                datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            ))
            
            conn.commit()
            conn.close()
            
            flash('Registration successful! Thank you for becoming a donor.', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f'Error during registration: {str(e)}', 'error')
            return redirect(url_for('register_donor'))
    
    return render_template('register.html')

@app.route('/request', methods=['GET', 'POST'])
def blood_request():
    """Blood request page"""
    if request.method == 'POST':
        try:
            data = request.form
            conn = get_db_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO blood_requests (
                    patient_name, blood_group, units_required, hospital_name,
                    contact_person, phone, email, urgency, city, request_date, notes
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                data['patient_name'],
                data['blood_group'],
                int(data['units_required']),
                data['hospital_name'],
                data['contact_person'],
                data['phone'],
                data.get('email', ''),
                data['urgency'],
                data['city'],
                datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                data.get('notes', '')
            ))
            
            conn.commit()
            conn.close()
            
            flash('Blood request submitted successfully! We will contact suitable donors.', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash(f'Error submitting request: {str(e)}', 'error')
            return redirect(url_for('blood_request'))
    
    return render_template('request.html')

@app.route('/search')
def search_donors():
    """Search donors page"""
    blood_group = request.args.get('blood_group', '')
    city = request.args.get('city', '')
    
    conn = get_db_connection()
    
    if blood_group or city:
        query = 'SELECT * FROM donors WHERE available = 1'
        params = []
        
        if blood_group:
            query += ' AND blood_group = ?'
            params.append(blood_group)
        
        if city:
            query += ' AND city LIKE ?'
            params.append(f'%{city}%')
        
        query += ' ORDER BY registration_date DESC'
        donors = conn.execute(query, params).fetchall()
    else:
        donors = []
    
    conn.close()
    
    return render_template('search.html', donors=donors, 
                         search_blood_group=blood_group, 
                         search_city=city)

@app.route('/donors')
def view_donors():
    """View all donors"""
    conn = get_db_connection()
    donors = conn.execute('''
        SELECT * FROM donors 
        ORDER BY registration_date DESC
    ''').fetchall()
    conn.close()
    
    return render_template('donors.html', donors=donors)

@app.route('/requests')
def view_requests():
    """View all blood requests"""
    status_filter = request.args.get('status', 'all')
    
    conn = get_db_connection()
    
    if status_filter == 'all':
        requests = conn.execute('''
            SELECT * FROM blood_requests 
            ORDER BY request_date DESC
        ''').fetchall()
    else:
        requests = conn.execute('''
            SELECT * FROM blood_requests 
            WHERE status = ?
            ORDER BY request_date DESC
        ''', (status_filter,)).fetchall()
    
    conn.close()
    
    return render_template('requests.html', requests=requests, status_filter=status_filter)

@app.route('/api/update_request_status/<int:request_id>', methods=['POST'])
def update_request_status(request_id):
    """Update blood request status"""
    try:
        data = request.get_json()
        status = data.get('status')
        
        conn = get_db_connection()
        conn.execute('UPDATE blood_requests SET status = ? WHERE id = ?', (status, request_id))
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Status updated successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 400

@app.route('/api/update_donor_availability/<int:donor_id>', methods=['POST'])
def update_donor_availability(donor_id):
    """Update donor availability"""
    try:
        data = request.get_json()
        available = data.get('available')
        
        conn = get_db_connection()
        conn.execute('UPDATE donors SET available = ? WHERE id = ?', (available, donor_id))
        conn.commit()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Availability updated successfully'})
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 400

@app.route('/dashboard')
def dashboard():
    """Admin dashboard with statistics"""
    conn = get_db_connection()
    
    # Get comprehensive statistics
    stats = {
        'total_donors': conn.execute('SELECT COUNT(*) as count FROM donors').fetchone()['count'],
        'available_donors': conn.execute('SELECT COUNT(*) as count FROM donors WHERE available = 1').fetchone()['count'],
        'total_requests': conn.execute('SELECT COUNT(*) as count FROM blood_requests').fetchone()['count'],
        'pending_requests': conn.execute('SELECT COUNT(*) as count FROM blood_requests WHERE status = "pending"').fetchone()['count'],
        'fulfilled_requests': conn.execute('SELECT COUNT(*) as count FROM blood_requests WHERE status = "fulfilled"').fetchone()['count'],
        'total_donations': conn.execute('SELECT COUNT(*) as count FROM donations').fetchone()['count'],
    }
    
    # Blood group distribution
    blood_distribution = conn.execute('''
        SELECT blood_group, 
               COUNT(*) as total_count,
               SUM(CASE WHEN available = 1 THEN 1 ELSE 0 END) as available_count
        FROM donors 
        GROUP BY blood_group
        ORDER BY blood_group
    ''').fetchall()
    
    # Recent requests
    recent_requests = conn.execute('''
        SELECT * FROM blood_requests 
        ORDER BY request_date DESC 
        LIMIT 5
    ''').fetchall()
    
    # Recent donors
    recent_donors = conn.execute('''
        SELECT * FROM donors 
        ORDER BY registration_date DESC 
        LIMIT 5
    ''').fetchall()
    
    conn.close()
    
    return render_template('dashboard.html', 
                         stats=stats,
                         blood_distribution=blood_distribution,
                         recent_requests=recent_requests,
                         recent_donors=recent_donors)

@app.route('/about')
def about():
    """About page with information about blood donation"""
    return render_template('about.html')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
