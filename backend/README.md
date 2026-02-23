# AI Resume Analytics System - Local MVP Backend

A locally runnable, rule-based backend for analyzing resumes.

## Requirements
- Python 3.9+
- Tesseract OCR (must be installed on system and in PATH, or configured in `file_parser.py`)

## Installation

1.  **Navigate to backend directory**:
    ```bash
    cd backend
    ```

2.  **Create virtual environment (optional but recommended)**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

4.  **Download spaCy model**:
    ```bash
    python -m spacy download en_core_web_sm
    ```

## Running the App

Run the server using `uvicorn`:

```bash
uvicorn backend.main:app --reload
```
*Note: Run this from the root `ai-resume-analytics` folder if `backend` is a module, or adjust path accordingly.*
*Best practice: Run from `ai-resume-analytics` root:*
```bash
uvicorn backend.main:app --reload
```

## API Documentation

Once running, open your browser to:
[http://localhost:8000/docs](http://localhost:8000/docs)

### Key Endpoints
- **POST /api/upload**: Upload a resume (PDF/DOCX/Image).
- **GET /api/resumes**: List all resumes.
- **GET /api/resume/{id}**: Get details.
- **GET /api/hr/export/csv**: Download CSV.
- **GET /api/hr/export/pdf/{id}**: Download PDF report.

## Project Structure
- `backend/services`: NLP and logic.
- `backend/routes`: API endpoints.
- `backend/uploads`: Stored resume files.
- `backend/resume.db`: SQLite database.
