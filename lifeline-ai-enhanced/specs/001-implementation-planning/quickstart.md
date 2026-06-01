# LifeLine AI - Development Quick Start Guide

**Version:** 1.0  
**Last Updated:** May 31, 2026

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Local Development Setup](#local-development-setup)
3. [Running the Application](#running-the-application)
4. [Frontend Development](#frontend-development)
5. [Backend API Testing](#backend-api-testing)
6. [Database Management](#database-management)
7. [Troubleshooting](#troubleshooting)
8. [Common Commands](#common-commands)

---

## Prerequisites

Before starting, ensure you have:

### System Requirements
- **OS:** Windows 10+, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **RAM:** 8GB minimum (16GB recommended)
- **Disk Space:** 10GB free

### Required Software

#### 1. Python 3.9+
```bash
# Check if Python is installed
python --version

# Download from: https://www.python.org/downloads/
# For Windows: Use the installer, check "Add Python to PATH"
# For Mac: Use Homebrew - brew install python
# For Linux: sudo apt-get install python3 python3-pip
```

#### 2. Git
```bash
# Check if Git is installed
git --version

# Download from: https://git-scm.com/download
```

#### 3. Code Editor (VS Code recommended)
```bash
# Download from: https://code.visualstudio.com/
# Install recommended extensions:
#   - Python (Microsoft)
#   - Pylance (Microsoft)
#   - REST Client (Huachao Mao)
#   - HTML CSS Support (Ecmel)
#   - JavaScript (ES6) Code Snippets (Charalampos Karypidis)
```

#### 4. SQLite Browser (Optional but helpful)
```bash
# Download from: https://sqlitebrowser.org/
# Or use: DB Browser for SQLite
```

---

## Local Development Setup

### 1. Clone the Repository

```bash
# Open terminal/command prompt
cd ~/projects  # or any directory where you want the project

# Clone the repository
git clone <repository-url>
cd lifeline-ai-command-center

# Create feature branch
git checkout -b 001-implementation-planning
```

### 2. Create Python Virtual Environment

```bash
# Windows Command Prompt
python -m venv venv
venv\Scripts\activate

# Windows PowerShell
python -m venv venv
.\venv\Scripts\Activate.ps1

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

**What this does:** Creates an isolated Python environment for this project with its own packages

### 3. Install Dependencies

```bash
# Upgrade pip to latest version
pip install --upgrade pip

# Install all required packages from requirements.txt
pip install -r requirements.txt
```

**Installed packages include:**
- Flask (web framework)
- SQLAlchemy (database ORM)
- Pandas (data processing)
- Scikit-learn (ML)
- Prophet (time-series forecasting)
- Geopy (geocoding)

### 4. Set Up Environment Variables

```bash
# Copy example .env file
# Windows
copy .env.example .env

# macOS/Linux
cp .env.example .env

# Edit .env file with your settings (usually defaults work for local dev)
```

**Important variables:**
```
FLASK_ENV=development
DATABASE_URL=sqlite:///lifeline.db
FLASK_DEBUG=True
SECRET_KEY=your-secret-key-here-change-for-production
```

### 5. Initialize Database

```bash
# Create database and run migrations
python -m flask db upgrade

# Seed database with sample data
python scripts/seed_data.py

# Verify database was created
# File should exist: lifeline.db
```

### 6. Create First Admin User (Optional)

```bash
# Create admin user for testing
python scripts/create_admin_user.py --email admin@lifeline.ai --password admin123
```

---

## Running the Application

### Start Development Server

```bash
# Activate virtual environment first (if not already activated)
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate     # Windows

# Start Flask development server
python app.py

# Or use flask command for more options
flask run --host=0.0.0.0 --port=5000

# Server will start at: http://localhost:5000
```

**Expected output:**
```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Press CTRL+C to quit
```

### Access the Application

- **Web Dashboard:** http://localhost:5000
- **API Documentation:** http://localhost:5000/api/docs (if Swagger enabled)
- **Health Check:** http://localhost:5000/api/v1/health

---

## Frontend Development

### Running with Live Reload

```bash
# Install Python live reload extension (optional but recommended)
pip install python-livereload

# Run with live reload
python scripts/run_with_livereload.py
```

### Frontend File Structure

```
static/
├── css/
│   └── style.css           # Main stylesheet
├── js/
│   ├── app.js              # Main application logic
│   ├── dashboard.js        # Dashboard-specific code
│   ├── chatbot.js          # Chatbot UI
│   └── voice.js            # Voice input/output
└── images/
    └── logos, icons, etc.

templates/
├── index.html              # Home page
├── dashboard.html          # Main SOS dashboard
├── analytics.html          # Analytics dashboard
├── result.html             # Result page
└── components/             # Reusable HTML components
```

### Browser DevTools

**Chrome/Firefox DevTools (Press F12):**

1. **Console Tab:**
   - View JavaScript errors and logs
   - Test API calls: `fetch('/api/v1/emergencies').then(r => r.json()).then(console.log)`

2. **Network Tab:**
   - Monitor API calls and responses
   - Check request/response payloads
   - Monitor WebSocket connections

3. **Application Tab:**
   - View localStorage and sessionStorage
   - Check cookies
   - Inspect cache

### Testing Frontend Locally

```html
<!-- Test API call from browser console -->
<script>
fetch('/api/v1/emergencies', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({
    caller_phone: '+919876543210',
    location: {latitude: 17.3850, longitude: 78.4867},
    emergency_type: 'Medical',
    severity_score: 8,
    description: 'Test emergency'
  })
})
.then(r => r.json())
.then(console.log);
</script>
```

---

## Backend API Testing

### Using REST Client Extension (VS Code)

1. Install "REST Client" extension in VS Code
2. Create file: `api-tests.http`

```http
### Get list of emergencies
GET http://localhost:5000/api/v1/emergencies
Authorization: Bearer <jwt-token>

### Create new emergency
POST http://localhost:5000/api/v1/emergencies
Content-Type: application/json

{
  "caller_phone": "+919876543210",
  "location": {
    "latitude": 17.3850,
    "longitude": 78.4867,
    "address": "Gachibowli, Hyderabad"
  },
  "emergency_type": "Medical",
  "severity_score": 8,
  "description": "Chest pain"
}

### Get emergency details
GET http://localhost:5000/api/v1/emergencies/EMR-20260531-001
Authorization: Bearer <jwt-token>

### Get nearest ambulance
GET http://localhost:5000/api/v1/ambulances/nearest?latitude=17.3850&longitude=78.4867&max_distance_km=10
Authorization: Bearer <jwt-token>
```

3. Click "Send Request" or press Ctrl+Alt+R

### Using curl Command

```bash
# Get list of hospitals near a location
curl -X GET 'http://localhost:5000/api/v1/hospitals?latitude=17.3850&longitude=78.4867&limit=5' \
  -H 'Authorization: Bearer <jwt-token>'

# Create emergency
curl -X POST http://localhost:5000/api/v1/emergencies \
  -H 'Content-Type: application/json' \
  -d '{
    "caller_phone": "+919876543210",
    "location": {"latitude": 17.3850, "longitude": 78.4867},
    "emergency_type": "Medical",
    "severity_score": 8,
    "description": "Chest pain"
  }'
```

### Using Python Requests Library

```python
import requests

# Get hospitals
response = requests.get(
    'http://localhost:5000/api/v1/hospitals',
    params={
        'latitude': 17.3850,
        'longitude': 78.4867,
        'limit': 5
    },
    headers={'Authorization': 'Bearer <jwt-token>'}
)
print(response.json())

# Create emergency
response = requests.post(
    'http://localhost:5000/api/v1/emergencies',
    json={
        'caller_phone': '+919876543210',
        'location': {'latitude': 17.3850, 'longitude': 78.4867},
        'emergency_type': 'Medical',
        'severity_score': 8,
        'description': 'Chest pain'
    }
)
print(response.json())
```

---

## Database Management

### View Database Contents

#### Using SQLite CLI

```bash
# Open SQLite CLI
sqlite3 lifeline.db

# List all tables
.tables

# View emergency table schema
.schema emergencies

# Query data
SELECT * FROM emergencies LIMIT 5;

# Exit
.exit
```

#### Using DB Browser for SQLite

1. Download: https://sqlitebrowser.org/
2. Open: File → Open → select `lifeline.db`
3. Browse tables and data in GUI

### Database Migrations

```bash
# Create new migration (after schema changes)
flask db migrate -m "Add new column to emergencies"

# View migration file in: migrations/versions/
# Edit migration file if needed

# Apply migration
flask db upgrade

# Rollback last migration
flask db downgrade

# View migration history
flask db history
```

### Reset Database (for development)

```bash
# Delete existing database
rm lifeline.db  # macOS/Linux
del lifeline.db # Windows

# Recreate fresh database
python -m flask db upgrade
python scripts/seed_data.py
```

### Query Database from Python

```python
from app import app, db
from app.models import Emergency, Ambulance, Hospital

# Use app context
with app.app_context():
    # Get all emergencies
    emergencies = Emergency.query.all()
    
    # Get specific emergency
    emergency = Emergency.query.filter_by(emergency_id='EMR-20260531-001').first()
    
    # Get hospitals within distance
    hospitals = Hospital.query.filter(
        Hospital.location_lat.between(17.37, 17.39),
        Hospital.location_lng.between(78.47, 78.51)
    ).all()
    
    # Add new data
    new_emergency = Emergency(
        caller_phone='+919876543210',
        location_lat=17.3850,
        location_lng=78.4867,
        emergency_type='Medical',
        severity_score=8
    )
    db.session.add(new_emergency)
    db.session.commit()
```

---

## Running Tests

### Run All Tests

```bash
# Run all unit tests with coverage
pytest tests/ -v --cov=app

# Run specific test file
pytest tests/test_emergency_intake.py -v

# Run specific test
pytest tests/test_emergency_intake.py::test_create_emergency -v
```

### Test Output

```
tests/test_emergency_intake.py::test_create_emergency PASSED    [ 25%]
tests/test_emergency_intake.py::test_validate_location PASSED   [ 50%]
tests/test_hospital_intelligence.py::test_recommend_hospitals PASSED [ 75%]

======================== 3 passed in 0.45s ========================
Coverage: 87%
```

### Create New Test

```python
# tests/test_ambulance_discovery.py

import pytest
from app import app, db
from app.models import Ambulance

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        with app.app_context():
            yield client

def test_find_nearest_ambulance(client):
    # Create test ambulance
    ambulance = Ambulance(
        ambulance_id='AMB-001',
        location_lat=17.3850,
        location_lng=78.4867,
        status='available'
    )
    db.session.add(ambulance)
    db.session.commit()
    
    # Test API
    response = client.get('/api/v1/ambulances/nearest?latitude=17.3850&longitude=78.4867')
    
    assert response.status_code == 200
    assert response.json['success'] == True
    assert response.json['nearest_ambulance']['ambulance_id'] == 'AMB-001'
```

---

## Troubleshooting

### Port Already in Use

```bash
# Error: Address already in use
# Solution: Kill process using port 5000

# Windows
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# macOS/Linux
lsof -i :5000
kill -9 <PID>

# Or use different port
flask run --port=5001
```

### Import Errors

```bash
# Error: ModuleNotFoundError: No module named 'flask'
# Solution: Ensure virtual environment is activated

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

# Then install dependencies
pip install -r requirements.txt
```

### Database Corruption

```bash
# Error: database disk image is malformed
# Solution: Delete and recreate database

rm lifeline.db
python -m flask db upgrade
python scripts/seed_data.py
```

### CORS Issues

```
Access to XMLHttpRequest from origin 'http://localhost:3000' 
has been blocked by CORS policy
```

**Solution:** Ensure CORS is properly configured in `app.py`:

```python
from flask_cors import CORS
CORS(app, origins=['http://localhost:5000', 'http://localhost:3000'])
```

### CSS/JavaScript Not Loading

```bash
# Clear browser cache (Ctrl+Shift+Delete) and reload (Ctrl+Shift+R)
# Check browser console (F12) for 404 errors
# Ensure static files are in correct directory

# Verify file paths:
# static/css/style.css
# static/js/app.js
# templates/index.html
```

---

## Common Commands

### Development Workflow

```bash
# Activate environment
source venv/bin/activate  # or venv\Scripts\activate on Windows

# Start server
python app.py

# In another terminal - run tests
pytest tests/ -v

# In another terminal - run linter
pylint app/ --disable=all --enable=E,F

# Format code
black app/ tests/

# Check code style
flake8 app/ --max-line-length=120
```

### Git Workflow

```bash
# See what you changed
git status
git diff

# Stage and commit
git add -A
git commit -m "Feature: Add emergency intake API"

# Push to repository
git push origin 001-implementation-planning

# Create pull request on GitHub
# Get feedback → Make changes → Push again
```

### Database Workflow

```bash
# Check database state
sqlite3 lifeline.db ".tables"

# Make schema change in models.py

# Create migration
flask db migrate -m "Add new column"

# Review migration file in migrations/versions/

# Apply migration
flask db upgrade

# Commit to git
git add migrations/versions/
git commit -m "Add database migration"
```

### Documentation Workflow

```bash
# Build API documentation
pip install sphinx
sphinx-quickstart docs

# Generate HTML docs
cd docs
make html

# Open in browser
open _build/html/index.html
```

---

## Next Steps After Setup

1. **Read the Documentation:**
   - Read [spec.md](../../spec.md) - Full feature specification
   - Read [ARCHITECTURE.md](../../ARCHITECTURE.md) - System design
   - Read [WORKFLOWS.md](../../WORKFLOWS.md) - User journeys

2. **Explore the Codebase:**
   ```bash
   # Look at the project structure
   tree -L 3 -I 'venv|__pycache__'
   
   # Look at main app file
   cat app.py
   
   # Explore tests
   ls tests/
   ```

3. **Run the Application:**
   ```bash
   # Start server
   python app.py
   
   # In browser: http://localhost:5000
   # Test API: http://localhost:5000/api/v1/emergencies
   ```

4. **Create Your First Feature:**
   - Pick a small API endpoint to implement
   - Write tests first (TDD)
   - Implement the feature
   - Test manually
   - Commit and create PR

---

## Getting Help

### Resources

1. **Flask Documentation:** https://flask.palletsprojects.com/
2. **SQLAlchemy ORM:** https://docs.sqlalchemy.org/
3. **REST API Best Practices:** https://restfulapi.net/
4. **Git Tutorials:** https://git-scm.com/doc

### Team Communication

- **Slack/Discord:** Ask in #development channel
- **Issues:** Create GitHub issue with details
- **Pull Requests:** Include description and test results
- **Pair Programming:** Schedule with senior developer

---

## Performance Tips

```bash
# Profile Flask app to find slow functions
pip install flask-profiler

# Monitor database queries
pip install flask-sqlalchemy-explain

# Load test the application
pip install locust

# Check code coverage
pytest --cov=app tests/
```

---

## Deployment (Development to Production)

```bash
# Build Docker image
docker build -t lifeline-ai:latest .

# Run with Docker Compose
docker-compose up

# Services available at:
# - Web: http://localhost:5000
# - Database: localhost:5432 (PostgreSQL)
```

---

**Last Updated:** May 31, 2026  
**Status:** Ready for Development  
**Maintainer:** Tech Lead
