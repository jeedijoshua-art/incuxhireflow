# HireFlow

HireFlow is an AI-powered interview platform that tracks expressions, analyzes resumes, and conducts mock interviews to help candidates prepare.

## 🚀 Getting Started

Follow these instructions to get a copy of the project up and running on your local machine for development and testing.

### Prerequisites

You need the following installed on your machine (macOS, Windows, or Linux):
- **Node.js**: v20 or higher (an `.nvmrc` is included)
- **Python**: v3.9 - v3.12 (for backend AI services)
- **Git**

### 1. Clone the Repository

```bash
git clone https://github.com/your-org/hireflow.git
cd hireflow
```

### 2. Environment Variables

The project requires configuration for both the frontend and backend. 

#### Frontend Configuration
1. Copy the example file in the root directory:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` and configure your Google Client ID:
   ```
   VITE_GOOGLE_CLIENT_ID=your_google_client_id_here
   ```

#### Backend Configuration
1. Navigate to the backend directory and copy the example file:
   ```bash
   cd backend
   cp .env.example .env
   ```
2. Open `backend/.env` and add your API keys:
   ```
   GEMINI_API_KEY=your_gemini_api_key_here
   GROQ_API_KEY=your_groq_api_key_here
   ```

### 3. Google OAuth Setup (Localhost)

To enable Google Login on your local machine:
1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a new project or select an existing one.
3. Navigate to **APIs & Services > Credentials**.
4. Create an **OAuth 2.0 Client ID** (Web application).
5. Set **Authorized JavaScript origins** to `http://localhost:5173`.
6. Set **Authorized redirect URIs** to `http://localhost:5173`.
7. Copy the generated Client ID and paste it into your root `.env` file as `VITE_GOOGLE_CLIENT_ID`.

### 4. Database Setup

HireFlow uses SQLite for local development. 
- The database (`hireflow.db`) is automatically generated on backend startup if it doesn't exist.
- No manual schema creation or seeding is strictly necessary for standard development, as migrations run on app initialization.

### 5. Running the Project

You can run the project using the provided cross-platform scripts or via npm.

#### Option A: One-Click Startup (Recommended)
**macOS/Linux:**
```bash
./start-all.sh
```
**Windows:**
```cmd
start-all.bat
```

#### Option B: Manual Startup
**Start the Backend:**
```bash
# macOS/Linux
./start-backend.sh

# Windows
start-backend.bat
```
**Start the Frontend:**
```bash
# macOS/Linux
./start-frontend.sh

# Windows
start-frontend.bat
```

*(Alternatively, you can use `npm run start:frontend` and `npm run start:backend` from the root directory).*

## 📁 Project Structure

```text
hireflow/
├── backend/                  # Python FastAPI Backend
│   ├── api/                  # API Gateway and Routes
│   ├── expression-tracker/   # Computer Vision / Expression Module
│   ├── interview-engine/     # AI Interview Processing
│   ├── resume-analyzer/      # Document Parsing and NLP
│   ├── .env.example          # Backend Environment Template
│   └── requirements.txt      # Python Dependencies
├── src/                      # React Frontend
│   ├── app/                  # Application Core & Routing
│   ├── components/           # UI Components
│   └── pages/                # Views and Pages
├── .env.example              # Frontend Environment Template
├── package.json              # Node Dependencies
└── start-*.sh / .bat         # Cross-platform startup scripts
```

## ⚠️ Common Errors & Troubleshooting

- **"Missing Configuration" Screen (Frontend)**: You will see this if `VITE_GOOGLE_CLIENT_ID` is missing from your root `.env` file. Ensure you've followed the Google OAuth setup steps.
- **"CRITICAL ERROR: Missing required environment variables" (Backend)**: Ensure `backend/.env` exists and contains valid `GEMINI_API_KEY` and `GROQ_API_KEY` values.
- **Python `venv` issues**: If `start-backend.sh` fails to activate the virtual environment, manually run:
  ```bash
  cd backend
  python3 -m venv venv
  source venv/bin/activate
  pip install -r requirements.txt
  ```
- **Port Conflicts**: Ensure port `5173` (Frontend) and `8000` (Backend) are available on your machine.