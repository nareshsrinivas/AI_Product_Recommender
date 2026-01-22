# Product Recommendation System

A full-stack AI-powered product recommendation system using FastAPI, React, and Google Gemini.

## Features
- **Natural Language Search**: Users can describe their needs in plain English.
- **AI Recommendations**: Uses Google Gemini Pro to interpret user intent and recommend relevant products.
- **Product Catalog**: Displays available products in a responsive grid.
- **Modern UI**: Clean interface built with React and Vanilla CSS.

## Tech Stack
- **Frontend**: React, Vite, Axios
- **Backend**: FastAPI, SQLAlchemy, PostgreSQL, Google Gemini API
- **Database**: PostgreSQL

## Prerequisites
- Node.js & npm
- Python 3.8+
- PostgreSQL
- Google Gemini API Key

## Setup Instructions

### 1. Database Setup
Ensure PostgreSQL is running and create a database named `recommender_db`.
Update the `.env` file in `product-recommendation-system/` with your credentials:
```env
DATABASE_URL=postgresql://postgres:yourpassword@localhost:5432/recommender_db
GEMINI_API_KEY=your_api_key
```

### 2. Backend Setup
Navigate to the backend directory:
```bash
cd backend
```

Create a virtual environment and install dependencies:
```bash
python -m venv venv
# Windows
.\venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

Seed the database with sample products:
```bash
python seed.py
```

Start the server:
```bash
uvicorn app.main:app --reload
```
The API will be available at `http://localhost:8000`.

### 3. Frontend Setup
Navigate to the frontend directory:
```bash
cd frontend
```

Install dependencies:
```bash
npm install
```

Start the development server:
```bash
npm run dev
```
The application will be available at `http://localhost:5173`.

## Usage
1. Open the frontend in your browser.
2. View the list of all available products.
3. Type a preference in the search box (e.g., "I need a cheap laptop for work").
4. Click "Find Matches" to see AI-curated recommendations.

## Project Structure
```
product-recommendation-system/
├── backend/            # FastAPI Application
│   ├── app/
│   │   ├── main.py     # API Endpoints
│   │   ├── models.py   # DB Models
│   │   └── ...
│   ├── seed.py         # Data Seeding Script
│   └── ...
├── frontend/           # React Application
│   ├── src/
│   │   ├── components/
│   │   └── ...
│   └── ...
└── README.md
```
