// Blood Donation Tracker - Main JavaScript

// Form Validation
document.addEventListener('DOMContentLoaded', function() {
    
    // Donor Registration Form Validation
    const donorForm = document.getElementById('donorForm');
    if (donorForm) {
        donorForm.addEventListener('submit', function(e) {
            if (!validateDonorForm()) {
                e.preventDefault();
            }
        });
    }
    
    // Blood Request Form Validation
    const requestForm = document.getElementById('requestForm');
    if (requestForm) {
        requestForm.addEventListener('submit', function(e) {
            if (!validateRequestForm()) {
                e.preventDefault();
            }
        });
    }
    
    // Initialize tooltips and animations
    initializeAnimations();
    
    // Blood group filter functionality
    initializeBloodGroupFilters();
});

// Validate Donor Registration Form
function validateDonorForm() {
    let isValid = true;
    
    // Name validation
    const name = document.getElementById('full_name');
    if (name && name.value.trim().length < 3) {
        showError(name, 'Name must be at least 3 characters long');
        isValid = false;
    } else if (name) {
        clearError(name);
    }
    
    // Age validation
    const age = document.getElementById('age');
    if (age && (age.value < 18 || age.value > 65)) {
        showError(age, 'Donor must be between 18 and 65 years old');
        isValid = false;
    } else if (age) {
        clearError(age);
    }
    
    // Weight validation
    const weight = document.getElementById('weight');
    if (weight && weight.value < 50) {
        showError(weight, 'Donor must weigh at least 50 kg');
        isValid = false;
    } else if (weight) {
        clearError(weight);
    }
    
    // Phone validation
    const phone = document.getElementById('phone');
    const phonePattern = /^[0-9]{10}$/;
    if (phone && !phonePattern.test(phone.value.replace(/[\s-]/g, ''))) {
        showError(phone, 'Please enter a valid 10-digit phone number');
        isValid = false;
    } else if (phone) {
        clearError(phone);
    }
    
    // Email validation
    const email = document.getElementById('email');
    const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (email && !emailPattern.test(email.value)) {
        showError(email, 'Please enter a valid email address');
        isValid = false;
    } else if (email) {
        clearError(email);
    }
    
    return isValid;
}

// Validate Blood Request Form
function validateRequestForm() {
    let isValid = true;
    
    // Patient name validation
    const patientName = document.getElementById('patient_name');
    if (patientName && patientName.value.trim().length < 3) {
        showError(patientName, 'Patient name must be at least 3 characters long');
        isValid = false;
    } else if (patientName) {
        clearError(patientName);
    }
    
    // Units validation
    const units = document.getElementById('units_required');
    if (units && (units.value < 1 || units.value > 10)) {
        showError(units, 'Units must be between 1 and 10');
        isValid = false;
    } else if (units) {
        clearError(units);
    }
    
    // Phone validation
    const phone = document.getElementById('phone');
    const phonePattern = /^[0-9]{10}$/;
    if (phone && !phonePattern.test(phone.value.replace(/[\s-]/g, ''))) {
        showError(phone, 'Please enter a valid 10-digit phone number');
        isValid = false;
    } else if (phone) {
        clearError(phone);
    }
    
    return isValid;
}

// Show error message
function showError(input, message) {
    const formGroup = input.closest('.form-group');
    let errorDiv = formGroup.querySelector('.error-message');
    
    if (!errorDiv) {
        errorDiv = document.createElement('div');
        errorDiv.className = 'error-message';
        formGroup.appendChild(errorDiv);
    }
    
    errorDiv.textContent = message;
    errorDiv.style.color = '#EA4335';
    errorDiv.style.fontSize = '0.875rem';
    errorDiv.style.marginTop = '0.25rem';
    input.style.borderColor = '#EA4335';
}

// Clear error message
function clearError(input) {
    const formGroup = input.closest('.form-group');
    const errorDiv = formGroup.querySelector('.error-message');
    
    if (errorDiv) {
        errorDiv.remove();
    }
    
    input.style.borderColor = '#E8EAED';
}

// Update Request Status
async function updateRequestStatus(requestId, status) {
    try {
        const response = await fetch(`/api/update_request_status/${requestId}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ status: status })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showNotification('Status updated successfully', 'success');
            setTimeout(() => location.reload(), 1000);
        } else {
            showNotification('Failed to update status', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showNotification('An error occurred', 'error');
    }
}

// Update Donor Availability
async function updateDonorAvailability(donorId, available) {
    try {
        const response = await fetch(`/api/update_donor_availability/${donorId}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ available: available })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showNotification('Availability updated successfully', 'success');
            setTimeout(() => location.reload(), 1000);
        } else {
            showNotification('Failed to update availability', 'error');
        }
    } catch (error) {
        console.error('Error:', error);
        showNotification('An error occurred', 'error');
    }
}

// Show Notification
function showNotification(message, type) {
    const notification = document.createElement('div');
    notification.className = `alert alert-${type === 'success' ? 'success' : 'error'}`;
    notification.textContent = message;
    notification.style.position = 'fixed';
    notification.style.top = '20px';
    notification.style.right = '20px';
    notification.style.zIndex = '9999';
    notification.style.minWidth = '300px';
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.opacity = '0';
        notification.style.transition = 'opacity 0.3s ease';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

// Initialize Animations
function initializeAnimations() {
    // Add fade-in animation to cards
    const cards = document.querySelectorAll('.card, .stat-card, .blood-group-card');
    
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver((entries) => {
        entries.forEach((entry, index) => {
            if (entry.isIntersecting) {
                setTimeout(() => {
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                }, index * 100);
                observer.unobserve(entry.target);
            }
        });
    }, observerOptions);
    
    cards.forEach(card => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        card.style.transition = 'all 0.5s ease';
        observer.observe(card);
    });
}

// Initialize Blood Group Filters
function initializeBloodGroupFilters() {
    const bloodGroupCards = document.querySelectorAll('.blood-group-card');
    
    bloodGroupCards.forEach(card => {
        card.addEventListener('click', function() {
            const bloodGroup = this.dataset.bloodGroup;
            if (bloodGroup) {
                window.location.href = `/search?blood_group=${bloodGroup}`;
            }
        });
    });
}

// Search functionality with debounce
let searchTimeout;
function searchDonors(query) {
    clearTimeout(searchTimeout);
    searchTimeout = setTimeout(() => {
        // Implement search logic here
        console.log('Searching for:', query);
    }, 300);
}

// Auto-dismiss alerts
document.addEventListener('DOMContentLoaded', function() {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            alert.style.transition = 'opacity 0.3s ease';
            setTimeout(() => alert.remove(), 300);
        }, 5000);
    });
});

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Add active class to current nav link
document.addEventListener('DOMContentLoaded', function() {
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-link');
    
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.style.color = 'var(--primary-red)';
            link.style.background = 'rgba(220, 20, 60, 0.05)';
        }
    });
});

// Print functionality
function printPage() {
    window.print();
}

// Export to CSV (for donor/request lists)
function exportToCSV(tableId, filename) {
    const table = document.getElementById(tableId);
    if (!table) return;
    
    let csv = [];
    const rows = table.querySelectorAll('tr');
    
    rows.forEach(row => {
        const cols = row.querySelectorAll('td, th');
        const csvRow = [];
        cols.forEach(col => {
            csvRow.push(col.textContent.trim());
        });
        csv.push(csvRow.join(','));
    });
    
    const csvContent = csv.join('\n');
    const blob = new Blob([csvContent], { type: 'text/csv' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = filename || 'export.csv';
    a.click();
    window.URL.revokeObjectURL(url);
}

// Counter animation for stats
function animateCounter(element, target, duration = 2000) {
    let start = 0;
    const increment = target / (duration / 16);
    
    const timer = setInterval(() => {
        start += increment;
        if (start >= target) {
            element.textContent = target;
            clearInterval(timer);
        } else {
            element.textContent = Math.floor(start);
        }
    }, 16);
}

// Initialize counters on page load
document.addEventListener('DOMContentLoaded', function() {
    const statNumbers = document.querySelectorAll('.stat-number');
    statNumbers.forEach(stat => {
        const target = parseInt(stat.textContent);
        if (!isNaN(target)) {
            stat.textContent = '0';
            
            const observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        animateCounter(stat, target);
                        observer.unobserve(entry.target);
                    }
                });
            });
            
            observer.observe(stat);
        }
    });
});
