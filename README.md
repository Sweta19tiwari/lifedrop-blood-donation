# Blood Donation Tracker - LifeDrop

A comprehensive web-based blood donation management system built with Flask, SQLite, HTML, CSS, and JavaScript.

## 🩸 Features

### Core Functionality
- **Donor Registration**: Complete registration system with validation
- **Blood Request Management**: Submit and track blood requests with urgency levels
- **Smart Search**: Find donors by blood group and location
- **Real-time Dashboard**: Admin dashboard with comprehensive statistics
- **Blood Group Distribution**: Visual representation of available blood types
- **Status Management**: Track donor availability and request fulfillment
- **Contact Management**: Direct access to donor phone and email

### User Interface
- Modern, responsive design with medical-themed aesthetics
- Smooth animations and transitions
- Mobile-friendly layout
- Interactive blood group cards
- Professional data tables
- Real-time form validation
- Toast notifications for user feedback

### Database Features
- SQLite database for data persistence
- Three main tables: donors, blood_requests, donations
- Automated database initialization
- Relationship tracking between donors and requests

## 🚀 Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Setup Steps

1. **Navigate to the project directory**
```bash
cd blood_donation_tracker
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Run the application**
```bash
python app.py
```

4. **Access the application**
Open your web browser and go to:
```
http://localhost:5000
```

## 📁 Project Structure

```
blood_donation_tracker/
│
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── blood_donation.db              # SQLite database (auto-created)
│
├── static/
│   ├── css/
│   │   └── style.css              # Main stylesheet
│   └── js/
│       └── main.js                # JavaScript for interactivity
│
└── templates/
    ├── base.html                  # Base template with header/footer
    ├── index.html                 # Home page
    ├── register.html              # Donor registration
    ├── request.html               # Blood request form
    ├── search.html                # Search donors
    ├── donors.html                # View all donors
    ├── requests.html              # View all requests
    ├── dashboard.html             # Admin dashboard
    └── about.html                 # Information about blood donation
```

## 💻 Technology Stack

### Backend
- **Python**: Core programming language
- **Flask**: Lightweight web framework
- **SQLite**: Embedded database

### Frontend
- **HTML5**: Page structure
- **CSS3**: Styling with custom design system
- **JavaScript**: Client-side interactivity
- **Font Awesome**: Icon library
- **Google Fonts**: Custom typography (Raleway, Playfair Display)

## 🎨 Design Features

### Color Palette
- Primary Red: #DC143C (Medical theme)
- Accent Gold: #FFD700
- Accent Teal: #20B2AA
- Success: #34A853
- Warning: #FBBC04
- Danger: #EA4335
- Info: #4285F4

### Typography
- Display Font: Playfair Display (headings)
- Body Font: Raleway (content)

### UI Components
- Modern card-based layouts
- Gradient backgrounds
- Box shadows and depth
- Smooth transitions
- Responsive grid system
- Interactive hover effects

## 📊 Database Schema

### Donors Table
- id (Primary Key)
- full_name
- blood_group
- age
- weight
- phone
- email
- address
- city
- state
- last_donation_date
- available (Boolean)
- registration_date

### Blood Requests Table
- id (Primary Key)
- patient_name
- blood_group
- units_required
- hospital_name
- contact_person
- phone
- email
- urgency (emergency/urgent/routine)
- city
- request_date
- status (pending/fulfilled/cancelled)
- notes

### Donations Table
- id (Primary Key)
- donor_id (Foreign Key)
- request_id (Foreign Key)
- donation_date
- units_donated
- notes

## 🔧 Key Functionalities

### 1. Donor Registration
- Comprehensive form validation
- Age verification (18-65 years)
- Weight check (minimum 50kg)
- Phone and email validation
- Blood group selection
- Location tracking

### 2. Blood Request System
- Patient information collection
- Blood group requirement
- Units specification (1-10 units)
- Urgency level selection
- Hospital and location details
- Contact person information

### 3. Search & Match
- Search by blood group
- Filter by city/location
- View donor availability
- Direct contact information
- Last donation date tracking

### 4. Dashboard
- Total donors count
- Available donors
- Pending requests
- Fulfilled requests
- Blood group distribution
- Recent activity tracking

### 5. Status Management
- Update donor availability
- Change request status
- Track donation history
- Monitor fulfillment

## 🎯 Usage Guide

### For Donors
1. Navigate to "Register as Donor"
2. Fill in personal information
3. Provide contact details
4. Submit registration
5. Your profile is now searchable by blood banks/hospitals

### For Requesters
1. Go to "Request Blood"
2. Enter patient and requirement details
3. Specify urgency level
4. Provide hospital information
5. Submit request
6. System will notify matching donors

### For Administrators
1. Access the Dashboard
2. View overall statistics
3. Monitor blood group availability
4. Manage pending requests
5. Update request statuses
6. View donor and request lists

## 📱 Responsive Design

The application is fully responsive and works seamlessly on:
- Desktop computers
- Tablets
- Mobile phones
- Different screen orientations

## 🔒 Security Features

- Input validation on client and server side
- SQL injection prevention through parameterized queries
- XSS protection
- Secure form submissions
- Data validation

## 🌟 Special Features

### Real-time Animations
- Counter animations for statistics
- Fade-in effects on scroll
- Smooth page transitions
- Interactive hover states

### Form Validation
- Live validation feedback
- Error messages
- Success notifications
- Field requirements checking

### Blood Compatibility
- Compatible blood type information
- Universal donor/receiver highlighting
- Blood group distribution charts
- Eligibility criteria

## 📈 Future Enhancements

Potential features for future versions:
- Email notifications to donors
- SMS alerts for urgent requests
- Donation appointment scheduling
- Blood bank inventory management
- Donor rewards program
- Multi-language support
- API for mobile apps
- Social media integration
- PDF report generation
- Advanced analytics

## 🐛 Troubleshooting

### Database Issues
If the database isn't created:
```bash
# Delete existing database
rm blood_donation.db

# Restart the application
python app.py
```

### Port Already in Use
If port 5000 is busy:
```python
# Edit app.py, change last line to:
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Module Not Found
Install missing dependencies:
```bash
pip install -r requirements.txt --upgrade
```

## 📝 License

This project is open-source and available for educational and non-commercial use.

## 👥 Contributing

Contributions, issues, and feature requests are welcome!

## 📧 Contact

For questions or support, please contact through the application's contact form or raise an issue in the repository.

## 🙏 Acknowledgments

- Font Awesome for icons
- Google Fonts for typography
- Flask community for excellent documentation
- All blood donors who save lives every day

---

**Remember: Every donation saves lives. Register today and be a hero!** 🩸❤️
