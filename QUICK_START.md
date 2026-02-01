# 🚀 Blood Donation Tracker - Quick Start Guide

## Installation & Setup (5 Minutes)

### Step 1: Prerequisites
Make sure you have Python 3.7+ installed on your system.
Check by running: `python --version` or `python3 --version`

### Step 2: Navigate to Project
```bash
cd blood_donation_tracker
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```
Or if you're using Python 3:
```bash
pip3 install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app.py
```
Or:
```bash
python3 app.py
```

### Step 5: Access the Application
Open your web browser and go to:
**http://localhost:5000**

That's it! The application is now running! 🎉

---

## First Time Usage

### Register Your First Donor
1. Click "Register as Donor" in the navigation menu
2. Fill in all required fields (marked with *)
3. Select your blood group
4. Enter your contact information
5. Click "Register as Donor"
6. You'll see a success message!

### Submit a Blood Request
1. Click "Request Blood" in the navigation
2. Enter patient details
3. Select blood group needed
4. Choose urgency level
5. Provide hospital and contact information
6. Click "Submit Blood Request"

### Search for Donors
1. Click "Find Donors"
2. Select a blood group from dropdown
3. Enter a city name (optional)
4. Click "Search Donors"
5. View matching donors with contact details

### View Dashboard
1. Click "Dashboard" in the navigation
2. See comprehensive statistics
3. View blood group distribution
4. Check recent requests and donors
5. Use quick actions for common tasks

---

## Key Features at a Glance

### 🩸 For Blood Donors
- Quick registration process
- Track your donation history
- Update your availability status
- Receive notifications for matching requests

### 🏥 For Hospitals/Requesters
- Submit urgent blood requests
- Search for compatible donors instantly
- Contact donors directly via phone/email
- Track request status (pending/fulfilled)

### 📊 For Administrators
- Comprehensive dashboard with statistics
- Monitor blood group availability
- Manage donor and request databases
- Update statuses and availability

---

## Common Tasks

### Update Donor Availability
1. Go to "Dashboard" or "All Donors"
2. Find the donor in the list
3. Click "Mark Available" or "Mark Unavailable"
4. Status updates immediately

### Change Request Status
1. Navigate to "All Requests"
2. Find the request to update
3. Click "Mark Fulfilled" when blood is arranged
4. Or click "Cancel" if needed

### Export Data
1. Go to "All Donors" page
2. Click "Export to CSV" button
3. Save the file to your computer
4. Open in Excel or any spreadsheet software

---

## Troubleshooting

### "Port already in use" Error
If you see an error that port 5000 is busy:
1. Open `app.py` in a text editor
2. Change the last line from `port=5000` to `port=5001`
3. Save and run again
4. Access at `http://localhost:5001`

### Database Not Creating
1. Make sure you're in the correct directory
2. Check that you have write permissions
3. Delete `blood_donation.db` if it exists
4. Run the application again

### Missing Module Errors
If you get "ModuleNotFoundError":
```bash
pip install flask werkzeug
```

---

## Default Data

The application starts with an empty database. You need to:
1. Register some donors first
2. Then submit blood requests
3. Use the search feature to match donors

---

## System Requirements

- **Operating System**: Windows, macOS, or Linux
- **Python**: Version 3.7 or higher
- **RAM**: Minimum 512 MB
- **Disk Space**: 50 MB (including dependencies)
- **Browser**: Any modern browser (Chrome, Firefox, Safari, Edge)

---

## Security Notes

- Change the `secret_key` in `app.py` for production use
- Don't expose the database file publicly
- Use HTTPS in production environments
- Implement user authentication for sensitive operations

---

## Getting Help

### Check the README
The `README.md` file contains detailed information about:
- Complete feature list
- Database schema
- Technology stack
- Advanced configurations

### Common Questions

**Q: Can I use this for a real blood bank?**
A: This is a demonstration project. For production use, add authentication, better security, and comply with healthcare regulations.

**Q: How do I add more blood groups?**
A: Edit the dropdown options in the registration and request HTML templates.

**Q: Can I customize the design?**
A: Yes! Edit `static/css/style.css` to change colors, fonts, and layout.

**Q: How do I backup my data?**
A: Simply copy the `blood_donation.db` file to a safe location.

---

## Next Steps

Once you're comfortable with the basics:
1. Explore the Dashboard for insights
2. Try searching for donors with different filters
3. Update donor availability statuses
4. Experiment with different urgency levels
5. Check the "About" page for blood donation information

---

## Support

For issues or questions:
- Check the README.md file
- Review the code comments in app.py
- Test with sample data first
- Ensure all dependencies are installed

---

**Happy Life Saving! 🩸❤️**

Remember: Every donation can save up to 3 lives!
