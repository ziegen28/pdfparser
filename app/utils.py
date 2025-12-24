def is_valid_text(text: str, min_length: int = 300) -> bool:
    return len(text.strip()) >= min_length
