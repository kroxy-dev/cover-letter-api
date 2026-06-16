# Cover Letter API

A FastAPI backend that generates AI-powered cover letters using the Groq API. Send a job title, company, and background — get a generated cover letter back, stored in a PostgreSQL database.

## Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | /health | Health check |
| GET | /applications | Get all applications |
| POST | /applications | Create application and generate cover letter |
| PUT | /applications/{id} | Update an application |
| DELETE | /applications/{id} | Delete an application |

## Run Locally

1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Create a `.env` file with the following:
DATABASE_URL=your_postgresql_connection_string

GROQ_API_KEY=your_groq_api_key
4. Start the server: `uvicorn main:app --reload`
5. Visit `http://localhost:8000/docs`

## Tech Stack

- FastAPI
- SQLAlchemy
- PostgreSQL
- Groq API
- Render (deployment)