# DHCP Server Simulator - Website (Simple)
This is a simple DHCP Server Simulator implemented as a web app using Flask (Python).
It **simulates** DHCP behavior (request / lease / release) in-memory and is meant for learning/demo purpose.

## Requirements
- Python 3.8+
- pip install -r requirements.txt

## Run
1. Create and activate a virtualenv (optional):
   ```bash
   python -m venv venv
   source venv/bin/activate    # Linux / macOS
   venv\Scripts\activate     # Windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the server:
   ```bash
   python app.py
   ```
4. Open http://127.0.0.1:5000 in your browser.

## Project structure
- app.py - Flask app + API endpoints
- dhcp_simulator.py - DHCP pool and lease logic
- templates/ - HTML templates (index.html, admin.html)
- static/ - CSS and JS files
- requirements.txt - pip dependencies
