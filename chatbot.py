from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from database import get_all_faqs


def get_chatbot_response(user_question):

    user_question = user_question.strip()

    if not user_question:
        return "Please enter a question."

    faqs = get_all_faqs()

    if not faqs:
        return (
            "I'm sorry! There are no FAQs available yet. "
            "Please contact the administrator."
        )

    questions = [faq["question"] for faq in faqs]
    answers = [faq["answer"] for faq in faqs]

    try:

        vectorizer = TfidfVectorizer(
            lowercase=True,
            stop_words="english",
            ngram_range=(1, 2)
        )

        faq_vectors = vectorizer.fit_transform(questions)

        user_vector = vectorizer.transform([user_question])

        similarities = cosine_similarity(
            user_vector,
            faq_vectors
        )

        best_match_index = similarities.argmax()

        best_score = similarities[0][best_match_index]

        # Minimum similarity requirement
        if best_score < 0.25:

            return (
                "I'm sorry, I couldn't find a suitable answer "
                "to your question. Could you try asking differently?"
            )

        return answers[best_match_index]

    except ValueError:

        return (
            "I'm sorry, I couldn't understand your question. "
            "Please try asking differently."
        )