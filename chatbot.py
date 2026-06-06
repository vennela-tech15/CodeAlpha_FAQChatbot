import tkinter as tk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

faq_questions = [
    "What is Artificial Intelligence",
    "What is Machine Learning",
    "What is Deep Learning",
    "What is Python",
    "What is Data Science",
    "What is NLP",
    "What is Computer Vision"
]

faq_answers = [
    "Artificial Intelligence enables machines to mimic human intelligence.",
    "Machine Learning is a subset of AI that learns from data.",
    "Deep Learning uses neural networks with multiple layers.",
    "Python is a popular programming language used in AI and ML.",
    "Data Science involves extracting insights from data.",
    "NLP stands for Natural Language Processing.",
    "Computer Vision helps computers understand images and videos."
]

vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(faq_questions)

def get_response():
    user_question = entry.get()

    if not user_question.strip():
        return

    user_vector = vectorizer.transform([user_question])

    similarity = cosine_similarity(user_vector, faq_vectors)

    index = similarity.argmax()

    chat_box.insert(tk.END, "You: " + user_question + "\n")
    chat_box.insert(tk.END, "Bot: " + faq_answers[index] + "\n\n")

    entry.delete(0, tk.END)

root = tk.Tk()
root.title("FAQ Chatbot")
root.geometry("700x500")

title = tk.Label(
    root,
    text="FAQ Chatbot",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

chat_box = tk.Text(root, height=20, width=80)
chat_box.pack(pady=10)

entry = tk.Entry(root, width=60)
entry.pack(pady=5)

send_btn = tk.Button(
    root,
    text="Send",
    command=get_response,
    width=20
)
send_btn.pack(pady=10)

root.mainloop()