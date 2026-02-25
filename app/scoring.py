def update_confidence(confidence, correct):
    if correct:
        confidence = min(confidence + 15, 100)
    else:
        confidence = max(confidence - 10, 0)
    return confidence