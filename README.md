Confidence Scores & Thresholds

Overview

This project demonstrates how confidence scores and thresholds are used in Computer Vision (CV) systems to make detection decisions. It explains how threshold values influence false positives and false negatives in AI-based proctoring applications.

Objective

- Understand confidence scores in CV models.
- Learn how thresholds affect detection accuracy.
- Explain threshold tuning with practical examples.
- Demonstrate candidate flagging based on confidence values.

Technologies Used

- Python
- FastAPI
- Uvicorn

Project Structure

confidence_scores_thresholds/
│
├── app.py
├── confidence.py
├── requirements.txt
└── README.md

Sample Input

{
  "detection_output": {
    "label": "phone",
    "confidence": 0.73
  },
  "threshold": 0.8
}

Sample Output

{
  "flagged": false,
  "reason": "Confidence below threshold",
  "recommendation": "Lower threshold if necessary"
}

How to Run

1. Install dependencies:

pip install -r requirements.txt

2. Start the server:

uvicorn app:app --reload

3. Open:

http://127.0.0.1:8000/docs

to test the APIs.

