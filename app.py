
import gradio as gr
import nltk
import re
from nltk.tokenize import wordpunct_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

faqs = [
    {
        "question": "What is artificial intelligence?",
        "answer": "Artificial Intelligence enables machines to perform tasks requiring human intelligence."
    },
    {
        "question": "What is AI?",
        "answer": "AI stands for Artificial Intelligence. It enables machines to perform intelligent tasks."
    },
    {
        "question": "What is machine learning?",
        "answer": "Machine Learning is a branch of AI that allows computers to learn from data."
    },
    {
        "question": "What is Python?",
        "answer": "Python is a popular programming language."
    },
    {
        "question": "What is ChatGPT?",
        "answer": "ChatGPT is an AI chatbot that understands and generates text."
    },
    {
        "question": "What is deep learning?",
        "answer": "Deep Learning is a part of machine learning that uses neural networks."
    }
]

def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9\s]', '', text)
    return " ".join(wordpunct_tokenize(text))

questions = [preprocess(faq["question"]) for faq in faqs]

vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(questions)

def chatbot_response(user_question):
    if not user_question.strip():
        return "Please enter a question."

    clean_question = preprocess(user_question)
    user_vector = vectorizer.transform([clean_question])

    similarity = cosine_similarity(user_vector, faq_vectors)
    best_match = similarity.argmax()

    if similarity.max() < 0.2:
        return "Sorry, I don't know the answer to this question."

    return faqs[best_match]["answer"]

demo = gr.Interface(
    fn=chatbot_response,
    inputs=gr.Textbox(label="Ask your Question"),
    outputs=gr.Textbox(label="Chatbot Answer"),
    title="AI FAQ Chatbot",
    description="Ask questions about Artificial Intelligence."
)

if __name__ == "__main__":
    demo.launch()
