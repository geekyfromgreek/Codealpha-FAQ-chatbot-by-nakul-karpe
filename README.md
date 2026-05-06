# CodeAlpha Gemini Chatbot 🤖

An AI-powered FAQ chatbot built with **Python Flask** and **Google Gemini API**.  
This project was created as part of the **CodeAlpha Internship Program**.

---

## 📌 Features

- 🔍 Checks local FAQ database before calling the API (saves tokens!)
- 🤖 Uses Google Gemini 1.5 Flash for intelligent responses
- 🌙 Modern dark-themed chat interface
- ⚡ Lightweight — no database, no heavy frameworks
- 📱 Responsive design (works on mobile too)
- 💬 Typing indicator animation
- ↕️ Auto-scroll to latest messages

---

## 🗂️ Project Structure

```
CodeAlpha_Gemini_Chatbot/
│
├── app.py                 # Flask backend + Gemini integration
├── faq_data.json          # Local FAQ knowledge base
├── requirements.txt       # Python dependencies
├── .env                   # API key (you add this)
│
├── templates/
│   └── index.html         # Chat UI structure
│
├── static/
│   ├── style.css          # Dark theme styling
│   └── script.js          # Frontend chat logic
│
└── README.md              # You're reading this!
```

---

## ⚙️ How It Works

```
User sends a question
        ↓
Backend checks faq_data.json
        ↓
  Match found? → Return local answer
  No match?   → Send to Gemini API → Return AI response
```

---

## 🚀 Setup Instructions

### 1. Clone or Download the Project

```bash
git clone https://github.com/geekyfromgreek/Codealpha-FAQ-chatbot-by-nakul-karpe.git
cd CodeAlpha_Gemini_Chatbot
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Add Your Gemini API Key

- Go to [Google AI Studio](https://aistudio.google.com/) and generate an API key
- Open the `.env` file and replace the placeholder:

```
GEMINI_API_KEY=your_actual_api_key_here
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

Go to: **http://127.0.0.1:5000**

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend language |
| Flask | Web framework |
| Gemini API | AI response generation |
| HTML/CSS/JS | Frontend interface |
| JSON | Local FAQ storage |

---

## 📸 Screenshot

> _Add a screenshot of your chatbot here after running it!_

---

## 📝 Notes

- The `.env` file contains your API key — **never push it to GitHub**
- Add `.env` to your `.gitignore` file before pushing
- The local FAQ is checked first to reduce unnecessary API calls
- You can add more questions to `faq_data.json` anytime

---

## 👨‍💻 Author

**Nakul Karpe**  
CodeAlpha Intern  
_Built with ❤️ using Flask and Gemini AI_
