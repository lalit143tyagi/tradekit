# Algorithmic Trading Platform

This project is an algorithmic trading platform with a web-based user interface to monitor trades, track events, and visualize market data.

## Features

- Real-time monitoring of trades and events.
- Live calculation and display of technical parameters on charts and tables.
- Tracking of multiple scripts.
- Simple trading strategy based on price and volume.

## Project Structure

- `backend/`: Contains the Python-based backend using FastAPI.
- `frontend/`: Contains the React-based frontend.

## Setup and Installation

### Prerequisites

- Python 3.8+
- Node.js and npm

### Backend Setup

1. **Navigate to the backend directory:**
   ```bash
   cd backend
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   - Create a `.env` file in the `backend` directory by copying the example:
     ```bash
     cp .env.example .env
     ```
   - Open the `.env` file and replace the placeholder values with your actual SmartAPI credentials.

5. **Run the backend server:**
   ```bash
   uvicorn app.main:app --reload
   ```
   The backend will be running at `http://localhost:8000`.

### Frontend Setup

1. **Navigate to the frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Run the frontend development server:**
   ```bash
   npm start
   ```
   The frontend will be running at `http://localhost:3000` and will connect to the backend API.