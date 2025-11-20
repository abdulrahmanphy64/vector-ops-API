🚀 Vector Ops API

A lightweight, production-ready microservice for performing vector-based mathematical operations.
The current version provides Euclidean distance computation with full input validation, structured logging, and automated tests.

Designed for ML workflows, data pipelines, and numerical computing tasks.

⭐ Features
  1. Euclidean Distance API Endpoint
  2. Full Input Validation
  3. Structured Logging to /logs
  4. Automated Unit Tests (pytest)
  5. Clean Project Layout Using Python Packages
  6. Easily Extensible for Additional Vector Operations

📂 Project Structure
vector-ops-api/
│
├── main.py
├── requirements.txt
├── setup.cfg
├── .gitignore
│
├── vector_distance/
│   ├── __init__.py
│   ├── compute_distance.py
│
├── tests/
│   ├── test_distance.py
│   ├── test_api.py
│
└── logs/

🔧 Installation
  1. Clone the repository
     git clone https://github.com/your-username/vector-ops-api.git
     cd vector-ops-api
  2. Create a virtual environment
     python -m venv env
     source env/bin/activate      # Mac/Linux
     env\Scripts\activate         # Windows
  3. Install dependencies
     pip install -r requirements.txt
     
🚀 Run the API
  python main.py

📡 API Usage
  POST /distance

Request Body
{
  "a": [3, 4],
  "b": [0, 0]
}

Response
{
  "result": 5
}

🧪 Running Tests
  To run all unit tests:
  pytest -v

Tests include:
  1. Vector math correctness
  2. Input validation
  3. API response structure
  4. Error handling
  

