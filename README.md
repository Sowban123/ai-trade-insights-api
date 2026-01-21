# 🚀 AI Trade Insights API  
Smart Market Intelligence for Indian Sectors using FastAPI & Google Gemini  

AI Trade Insights API is a backend service that analyzes Indian business sectors and generates professional market intelligence reports in Markdown format.  
It combines real-time web search with Google Gemini AI to provide actionable trade opportunities, trends, and strategic insights.

This project is independently configured, executed, and maintained by **P.S Mohammed Sowban**.

---

## 🔍 What This Project Does

You provide a sector name such as:
technology
pharmaceuticals
agriculture



The API will:
1. Fetch recent market news and data  
2. Analyze information using Google Gemini AI  
3. Generate a structured Markdown report  
4. Return the report through a secured API  

You can directly save the response as a `.md` file.

---
<img width="1051" height="1153" alt="image" src="https://github.com/user-attachments/assets/d4932064-ac4b-4bec-9db9-164c66d8b1a8" />


## ⚙️ Tech Stack

- Backend: FastAPI  
- AI Model: Google Gemini API  
- Web Search: DuckDuckGo  
- Authentication: API Key  
- Storage: In-memory only  
- Rate Limiting: Custom middleware  
- Language: Python 3.11+

---

## 🔐 Core Features

- API Key Authentication  
- Rate Limiting (10 requests/hour default)  
- AI-powered market analysis  
- Real-time web data usage  
- Markdown report generation  
- Swagger API documentation  
- Clean and modular architecture  

---

## 📁 Project Structure

ai-trade-insights-api/
├── main.py
├── config.py
├── auth/
│ └── middleware.py
├── services/
│ ├── ai_service.py
│ ├── search_service.py
│ └── analysis_service.py
├── utils/
│ ├── rate_limiter.py
│ └── validators.py
├── models/
│ └── schemas.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md



---

## 🚀 How to Run Locally

### 1. Clone the repository
git clone <your-repo-url>
cd ai-trade-insights-api



### 2. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate



### 3. Install dependencies
pip install -r requirements.txt



### 4. Create `.env` file
API_KEY=sowban_api_2026
GEMINI_API_KEY=your_real_gemini_api_key_here
RATE_LIMIT_REQUESTS=10
RATE_LIMIT_PERIOD=3600
DEBUG=True
SECRET_KEY=random_long_secret_string



### 5. Run the server
uvicorn main:app --reload

makefile
Copy code

Open:
http://127.0.0.1:8000/docs



---

## 🔓 Authentication

All requests require this header:

X-API-Key: sowban_api_2026



Use the **Authorize 🔓** button in Swagger UI.

---

## 📡 Main Endpoint

GET /api/v1/analyze/{sector}

makefile
Copy code

Example:
curl -X GET "http://127.0.0.1:8000/api/v1/analyze/technology"
-H "X-API-Key: sowban_api_2026"



---

## 📄 Sample Response

{
"status": "success",
"sector": "technology",
"timestamp": "2026-01-20T07:11:36Z",
"report": "# Market Analysis Report...",
"requests_remaining": 9
}



---

## 🧠 Example Sectors

- Technology  
- Pharmaceuticals  
- Agriculture  
- Banking  
- Automotive  
- Real Estate  
- Renewable Energy  

---

## 🛡️ Security

- API Key based authorization  
- Input validation  
- Rate limiting  
- Secure `.env` handling  
- Structured error responses  

---

## ⚠️ Error Codes

| Code | Meaning |
|------|-------|
| 200  | Success |
| 400  | Invalid sector |
| 401  | Unauthorized |
| 429  | Rate limit exceeded |
| 500  | Server error |

---

## 🧠 Why This Project Matters

This project demonstrates:
- AI integration in backend systems  
- Real-time data processing  
- Secure API design  
- Production-ready architecture  
- Practical AI implementation  

---

## 👨‍💻 About the Developer

**P.S Mohammed Sowban**  
Python & FastAPI Developer  

📧 Email: mohammedsowban008@gmail.com  
🐙 GitHub: https://github.com/Sowban123  

Focused on building secure, scalable backend systems and AI-powered APIs.

---

## 📌 License

MIT License – Free to use and modify.

---



