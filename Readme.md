# 💼 TalentScout - AI Hiring Assistant Chatbot

An intelligent AI-powered hiring assistant chatbot built with Streamlit, designed for TalentScout — a fictional tech recruitment agency. This chatbot helps screen candidates by collecting essential details and generating tailored technical questions based on their declared tech stack.

---

## 🚀 Features

- 👋 Greets and guides the candidate through the process  
- 📋 Collects key candidate information:  
  - Full Name  
  - Email Address  
  - Phone Number  
  - Current Location  
  - Years of Experience  
  - Desired Position  
  - Tech Stack (languages, tools, frameworks)  
- 🧠 Uses LLM (OpenRouter API) to generate 3–5 technical questions based on the tech stack  
- 💾 Saves all candidate responses in a `.json` file locally  
- 🛑 Gracefully exits when candidate types `exit`  
- ⚠️ Handles unexpected inputs using a fallback mechanism  
- 🌐 Deployable locally or on cloud (Streamlit Sharing, Render, etc.)

---

## 🛠 Tech Stack

- **Frontend/UI:** Streamlit  
- **Backend:** Python  
- **LLM API:** OpenRouter (compatible with GPT models)  
- **Others:** `.env` config, file storage  

---

## 📦 Installation Instructions

1. **Clone the Repository**
   ```bash
   git clone https://github.com/your-username/ai-hiring-assistant.git
   cd ai-hiring-assistant
   ```

2. **Create a Virtual Environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the Environment**
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On Mac/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Set Up Environment Variables**
   - Create a `.env` file:
     ```
     OPENROUTER_API_KEY=your-api-key-here
     ```
   - (You can get a free key from https://openrouter.ai)
   - Use `.env.example` as a reference.

6. **Run the App**
   ```bash
   streamlit run main.py
   ```

---

## 📷 Demo

> 💡 Optional: Include a Loom video or screenshot walkthrough here.  
> You can also run the app locally using the steps above.

---

## 🎯 Prompt Design

Prompts are structured to:
- Collect candidate info in a clean flow  
- Generate relevant, context-aware technical questions based on the declared tech stack  
- Gracefully handle exit and fallback scenarios

### Example Prompt for LLM:
> “Generate 3–5 technical interview questions for a candidate who is skilled in: Python, Django, PostgreSQL.”

---

## 🛡️ Data Privacy & Handling

- Candidate responses are stored locally in the `responses/` folder.  
- File format: `first_lastname.json`  
- Sensitive data is not shared or uploaded externally.  
- `.env` is ignored from version control to protect API keys.

---

## 📁 Project Structure

```
ai-hiring-assistant/
│
├── main.py             # Main Streamlit app
├── utils.py            # Helper functions & API logic
├── requirements.txt    # Python dependencies
├── responses/          # Saved candidate responses
├── .env                # (ignored) API key config
├── .env.example        # Example env file for setup
├── .gitignore
└── README.md
```

---

## 🤖 Future Enhancements (Optional)

- Sentiment analysis on candidate responses  
- Multilingual support  
- Personalized follow-up based on previous input  
- Cloud deployment with live link  

---

## 📌 Challenges & Solutions

| Challenge | Solution |
|----------|----------|
| Preventing API key leakage | Used `.env` and `.gitignore` |
| Maintaining user context | Used `st.session_state` |
| Handling unexpected inputs | Implemented basic fallback logic |
| Avoiding file creation errors | Checked if file/folder exists |

---

## ✅ Assignment Checklist

| Requirement                          | Status   |
|-------------------------------------|----------|
| Greet user                          | ✅ Done |
| Collect all required fields         | ✅ Done |
| Ask tech stack                      | ✅ Done |
| Generate 3–5 tailored questions     | ✅ Done |
| Store info locally                  | ✅ Done |
| UI in Streamlit                     | ✅ Done |
| API key hidden via `.env`           | ✅ Done |
| Exit handling with `exit` keyword   | ✅ Done |
| `.env.example` and instructions     | ✅ Done |
| README with all required sections   | ✅ Done |
| Optional: Deployment/demo video     | 🔲 You can add |

---

## 🧠 Author

- **Name:** *[Sai Sri Charan Kolli]*  
- **GitHub:** [https://github.com/280104](https://github.com/280104)  
- **Email:** *[charankolli573@gmail.com or saisricharankolli@gmail.com]*
