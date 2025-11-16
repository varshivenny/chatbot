# 🤖 Simple Chatbot (Flask Web App)

A beginner-friendly chatbot application built using **Python Flask** with a clean web UI.  
The chatbot supports both **rule-based responses** and **smart Wikipedia-based answers** for general questions.

---

## 🌟 Features

✔ Clean and simple web UI  
✔ Real-time chat using API  
✔ Rule-based responses for common greetings  
✔ Smart answers using Wikipedia  
✔ Easy to run and customize  
✔ Perfect for beginners and GitHub portfolios  

---

## 📁 Project Structure

```
chatbot-app/
│── app.py                # Main Flask backend
│── requirements.txt      # Dependencies
│── README.md             # Documentation
│
├── static/
│   └── style.css         # UI styling
│
└── templates/
    └── chat.html         # Chat UI page
```

---

## 🛠️ Installation & Running the App

### 1️⃣ Clone or download the project

```bash
git clone https://github.com/your-username/chatbot-app.git
cd chatbot-app
```

### 2️⃣ Install required packages

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the Flask server

```bash
python app.py
```

After running, open this link in your browser:

👉 **http://127.0.0.1:5000**

---

## 💬 How It Works

### 🔹 Rule-Based Responses
The bot replies to basic messages like:
- "hi"
- "hello"
- "how are you"
- "bye"

These are handled using a simple Python dictionary.

### 🔹 Wikipedia Smart Responses
For other questions (e.g., *"what is physics"* or *"who is APJ Abdul Kalam"*),  
the bot fetches a short summary from **Wikipedia** and returns it.

---

## 🧪 Example Questions to Try

- what is physics  
- who is apj abdul kalam  
- what is artificial intelligence  
- what is python programming  
- tell me about india  

---

## 🎨 Screenshots

(Add your screenshot after uploading)

```
![Chat UI Screenshot](screenshot.png)
```

---

## 📦 Dependencies

```
flask
wikipedia
beautifulsoup4
requests
```

---

## 🚀 Future Enhancements

✨ Add ChatGPT-style typing animation  
✨ Add dark mode UI  
✨ Add voice input & speech output  
✨ Replace Wikipedia with a local AI model  
✨ Deploy on HuggingFace Spaces  

---

## 📜 License

This project is open-source and free to use.

---

## ❤️ Author

Developed by **Korivi Varshitha**  
If you like this project, please ⭐ the repository!

