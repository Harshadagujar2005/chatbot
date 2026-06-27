# 🤖 Rule-Based Chatbot

A simple **Rule-Based Chatbot** developed using **Python**. The chatbot interacts with users through predefined rules and regular expressions, making it capable of responding to greetings, remembering the user's name during the conversation, and answering basic questions.

---

## 📌 Features

- 👋 Responds to greetings
- 🧠 Remembers the user's name during the session
- 😊 Answers common conversational questions
- ⏰ Handles simple queries (time, weather, etc.)
- 🙏 Responds to thank-you messages
- ❌ Gracefully exits when the user types `exit`, `quit`, or `bye`
- 🎲 Randomized responses for a more natural conversation

---

## 🛠️ Technologies Used

- Python
- Regular Expressions (`re`)
- Random Module (`random`)

---

## 📂 Project Structure

```
chatbot/
│
├── chatbot1.py
├── README.md
└── LICENSE
```

---

## ⚙️ How It Works

The chatbot uses **Regular Expressions (Regex)** to identify user inputs and generate suitable responses.

Supported interactions include:

- Greetings
- Asking the chatbot's name
- Introducing your name
- Remembering your name
- Asking about the chatbot's well-being
- Weather-related questions
- Time-related questions
- Thank-you messages
- Exit commands

If no predefined pattern matches the user's input, the chatbot returns a default fallback response.

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/Harshadagujar2005/chatbot.git
```

### Navigate to the Project

```bash
cd chatbot
```

### Run the Program

```bash
python chatbot1.py
```

---

## 💻 Example Interaction

```
🤖 Chatbot: Hello! I am your updated chatbot with memory.
Type 'exit' anytime to end the chat.

You: Hello
🤖 Chatbot: Hello! How can I help you today?

You: My name is Harshada
🤖 Chatbot: Nice to meet you, Harshada!

You: What is my name?
🤖 Chatbot: Of course! Your name is Harshada 😃

You: Thank you
🤖 Chatbot: You're most welcome! 🙌

You: Bye
🤖 Chatbot: Goodbye! Have a wonderful day 👋
```

---

## 📚 Concepts Used

- Rule-Based Artificial Intelligence
- Regular Expressions (Regex)
- Pattern Matching
- Conditional Statements
- Randomized Responses
- Session Memory (Temporary)

---

## 🔮 Future Improvements

- Add Natural Language Processing (NLP)
- Integrate speech recognition
- Add text-to-speech functionality
- Connect with APIs for real-time weather and time
- Store user information permanently using a database
- Build a graphical user interface (GUI)
- Deploy as a web application using Flask

---

## 📄 License

This project is licensed under the MIT License.

---

## 👩‍💻 Author

**Harshada Gahininath Gujar**

- GitHub: https://github.com/Harshadagujar2005

---

## ⭐ Support

If you found this project helpful, consider giving it a ⭐ on GitHub. It helps others discover the project and supports future improvements.
