# QA API Test Automation Portfolio (Python + Pytest)

This repository contains automated REST API test suites developed in **Python** using **Pytest** and the **Requests** library to validate HTTP status codes, JSON response structures, data integrity, and security checks against public REST APIs.

---

## 🛠️ Tech Stack
* **Language:** Python 3.14
* **Test Framework:** Pytest
* **HTTP Client:** Requests
* **Target API:** [JSONPlaceholder](https://jsonplaceholder.typicode.com/) (REST API Endpoints)

---

## 🧪 Automated Test Coverage
* **User Endpoints (`test_api_usuarios.py`):** Status code validation, user profile schema, and data type assertions.
* **Posts & Comments (`test_api_practice2.py`):** Collection length verification, filtering, and nested resource validation.
* **Fixtures & Data Audits (`test_fixtures.py`):** Reusable Pytest fixtures for setup/teardown and bulk payload verification across posts.
* **Photos, Tasks & Security Checks (`test_fotos.py`):** Payload validation across photo resources, task completion logic, and user security checks.

---

## ▶️ How to Run the Tests Locally

1. Install dependencies:
   ```bash
   pip install pytest requests
