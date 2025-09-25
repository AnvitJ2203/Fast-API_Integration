def process_text(text: str) -> dict:
    # Dummy NLP: returns word count
    words = text.split()
    return {"word_count": len(words), "preview": words[:10]}
