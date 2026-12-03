🤖 AI FAQ Chatbot

An AI-powered FAQ Chatbot developed using Python, Natural Language Processing (NLP), TF-IDF, Cosine Similarity, and Gradio.

📌 Project Overview

The AI FAQ Chatbot is designed to answer frequently asked questions related to Artificial Intelligence.

It processes user questions, compares them with predefined FAQ questions, identifies the most similar question, and displays the corresponding answer.

The project provides a simple and interactive web interface using Gradio.

✨ Features

- Interactive chatbot interface.
- Answers frequently asked questions.
- Text preprocessing using NLP techniques.
- TF-IDF vectorization for text representation.
- Cosine Similarity for question matching.
- Finds the best matching FAQ.
- Handles unknown questions with a fallback response.
- Easy-to-use web interface.

🛠️ Technologies Used

Technology| Purpose
Python| Main programming language
Gradio| User interface
NLTK| Text preprocessing and tokenization
Scikit-learn| TF-IDF and Cosine Similarity

📂 Project Structure

CodeAlpha_FAQ_Chatbot/
│
├── app.py
├── requirements.txt
└── README.md

⚙️ Installation

Step 1: Clone the repository

git clone YOUR_GITHUB_REPOSITORY_URL

Step 2: Open the project folder

cd CodeAlpha_FAQ_Chatbot

Step 3: Install dependencies

pip install -r requirements.txt

▶️ Run the Project

python app.py

The Gradio interface will start locally. Open the URL displayed in the terminal to use the chatbot.

🧠 How It Works

1. User enters a question.
2. The chatbot preprocesses the input text.
3. TF-IDF converts questions into numerical vectors.
4. Cosine Similarity compares the user question with stored FAQs.
5. The chatbot selects the best matching FAQ.
6. The corresponding answer is displayed.
7. If the similarity score is below the defined threshold, a fallback response is displayed.

🧪 Sample Testing

User Question| Expected Chatbot Response
What is Python?| Python is a popular programming language.
What is AI?| AI stands for Artificial Intelligence.
What is machine learning?| Machine Learning allows computers to learn from data.
What is deep learning?| Deep Learning uses neural networks.
Who is the Prime Minister of India?| Sorry, I don't know the answer to this question.

📸 Project Screenshots

Add your actual chatbot screenshots here after uploading them to this repository.

Example:

![Chatbot Interface](screenshots/chatbot.png)

🎯 Learning Outcomes

- Understanding basic NLP concepts.
- Learning text preprocessing.
- Working with TF-IDF vectorization.
- Understanding Cosine Similarity.
- Building an interactive chatbot using Gradio.
- Developing and testing a Python project.

👨‍💻 Developer

Dev Mishra

B.Tech CSE (AI & ML)

🏢 Internship Information

Organization: CodeAlpha

Domain: Artificial Intelligence

Project: Task 2 - Chatbot for FAQs

---

⭐ Developed as part of the CodeAlpha Artificial Intelligence Internship.
