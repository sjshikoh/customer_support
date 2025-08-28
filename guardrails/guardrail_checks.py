def guard_offensive(text: str) -> bool:
    bad_words = ["stupid", "idiot", "hate"]
    return any(word in text.lower() for word in bad_words)

def guard_negative(text: str) -> bool:
    negative_words = ["angry", "upset", "frustrated"]
    return any(word in text.lower() for word in negative_words)