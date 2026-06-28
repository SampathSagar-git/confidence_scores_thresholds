def check_detection(label,confidence,threshold):

    if confidence >= threshold:
        return{
            "flagged":True,
            "reason": "Confidence above threshold",
            "recommendation":"Flag candidate for review"
        }

    return {
        "flagged":False,
        "reason":"Confidence below threshold",
        "recommendation":"Lower threshold if necessary"
    }

    