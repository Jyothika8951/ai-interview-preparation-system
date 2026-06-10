🤖 AI Interview Preparation System
An AI-powered Interview Preparation System built using Python and Streamlit.  
It helps users generate interview questions, evaluate answers, and provide feedback using AI.

✨ Features
📄 Resume upload support
🤖 AI-based interview question generation
🧠 Answer evaluation using LLM (Groq API)
📊 Score + feedback generation
🏅 Final performance report
💬 Interactive Streamlit UI

🛠️ Tech Stack

- Python
- Streamlit
- Groq API (LLM)
- Agno
- PyPDF
- Git & GitHub

📁 Project Structure
AI_Interview/
│
├── app.py
├── agents/
│ ├── question_agent.py
│ ├── feedback_agent.py
│
├── requirements.txt
├── .gitignore
├── README.md

⚙️ How to Run

 1. Clone repo
```bash
git clone https://github.com/YOUR_USERNAME/AI_Interview.git
2. Go to folder
cd AI_Interview
3. Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows
4. Install dependencies
pip install -r requirements.txt
5. Run app
streamlit run app.py
🔐 Environment Variables
Create a .env file:
GROQ_API_KEY=your_api_key_here
👨‍💻 Author
Jyothika Kadavakollu

🚀 2. Create `.env.example` (VERY IMPORTANT)
Create a file:
.env.example
GROQ_API_KEY=your_key_here

🚀 3. Improve Project Structure (Professional Level)
Right now you have basic structure. Let’s upgrade it:
✅ New structure:
AI_Interview/
│
├── app.py
├── agents/
│   ├── question_agent.py
│   ├── feedback_agent.py
│
├── utils/
│   ├── pdf_reader.py
│   ├── helpers.py
│
├── ui/
│   ├── home.py
│   ├── dashboard.py
│
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
📌 What goes where?
🔹 utils/

Reusable logic:
PDF reading
text cleaning
helper functions
🔹 ui/
Frontend pages:
Streamlit pages
dashboard layout
🔹 agents/
AI logic:
question generation
feedback scoring
🚀 4. Add .gitignore (IMPORTANT)
Create .gitignore:
.env
__pycache__/
venv/
*.pyc
🚀 5. Commit & Push updates

Run:
git add .
git commit -m "added README, env example, improved structure"
git push
