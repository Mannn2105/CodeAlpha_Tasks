
"""
Amazon Review Sentiment and Emotion Analyzer
CodeAlpha Internship - Task 4

Sentiment classification: VADER
Emotion detection: NRC Emotion Lexicon
Dataset: UCI Sentiment Labelled Sentences
"""

import re
from pathlib import Path

import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer
from nrclex import NRCLex


# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "amazon_reviews.txt"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

EMOTIONS = [
    "anger",
    "anticipation",
    "disgust",
    "fear",
    "joy",
    "sadness",
    "surprise",
    "trust",
]


# --------------------------------------------------
# LOAD DATASET
# --------------------------------------------------

def load_reviews(file_path):

    if not file_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    records = []

    with open(file_path, "r", encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):

            line = line.strip()

            if not line:
                continue

            try:
                review, label = line.rsplit(maxsplit=1)

                if label not in ("0", "1"):
                    raise ValueError("Invalid label")

                records.append({
                    "review": review.strip(),
                    "original_label": int(label)
                })

            except ValueError:
                print(
                    f"Skipping invalid line: {line_number}"
                )

    if not records:
        raise ValueError("No valid reviews found.")

    df = pd.DataFrame(records)

    df = df.reset_index(drop=True)
    return df


# --------------------------------------------------
# TEXT PREPROCESSING
# --------------------------------------------------

def clean_text(text):

    text = text.lower()

    text = re.sub(
        r"http\S+|www\S+",
        "",
        text
    )

    text = re.sub(
        r"<.*?>",
        "",
        text
    )

    text = re.sub(
        r"[^a-zA-Z\s']",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


# --------------------------------------------------
# SENTIMENT ANALYSIS
# --------------------------------------------------

def classify_sentiment(text, analyzer):

    scores = analyzer.polarity_scores(text)

    compound = scores["compound"]

    if compound >= 0.05:
        sentiment = "Positive"

    elif compound <= -0.05:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    return sentiment, compound


# --------------------------------------------------
# EMOTION DETECTION
# --------------------------------------------------



from nrclex import NRCLex

EMOTIONS = [
    "anger",
    "anticipation",
    "disgust",
    "fear",
    "joy",
    "sadness",
    "surprise",
    "trust"
]



def detect_emotions(text):
    emotion_analyzer = NRCLex()

    # Load and process review text
    emotion_analyzer.load_raw_text(str(text))

    # Get word-level emotion mappings
    word_affect = emotion_analyzer._build_word_affect()

    emotion_scores = {
        emotion: 0 for emotion in EMOTIONS
    }

    # Count emotion matches
    for word, emotions in word_affect.items():
        for emotion in emotions:
            if emotion in emotion_scores:
                emotion_scores[emotion] += 1

    detected_emotions = [
        emotion
        for emotion, score in emotion_scores.items()
        if score > 0
    ]

    if detected_emotions:
        dominant_emotion = max(
            emotion_scores,
            key=emotion_scores.get
        )
    else:
        dominant_emotion = "No dominant emotion"

    return (
        emotion_scores,
        detected_emotions,
        dominant_emotion
    )

def detect_emotions(text):
    emotion_analyzer = NRCLex()

    # Load review text and perform emotion analysis
    emotion_analyzer.load_raw_text(str(text))

    # Retrieve emotion scores
    raw_scores = emotion_analyzer.raw_emotion_scores

    # Keep only the eight basic emotions
    emotion_scores = {
        emotion: raw_scores.get(emotion, 0)
        for emotion in EMOTIONS
    }

    # Identify emotions detected in the review
    detected_emotions = [
        emotion
        for emotion, score in emotion_scores.items()
        if score > 0
    ]

    # Find the dominant emotion
    if detected_emotions:
        dominant_emotion = max(
            emotion_scores,
            key=emotion_scores.get
        )
    else:
        dominant_emotion = "No dominant emotion"

    return emotion_scores, detected_emotions, dominant_emotion

# --------------------------------------------------
# ANALYZE ALL REVIEWS
# --------------------------------------------------

def analyze_reviews(df):

    analyzer = SentimentIntensityAnalyzer()

    results = []

    for row in df.itertuples(index=False):

        original_review = row.review

        cleaned_review = clean_text(
            original_review
        )

        sentiment, compound = classify_sentiment(
            original_review,
            analyzer
        )

        (
            emotion_scores,
            detected_emotions,
            dominant_emotion
        ) = detect_emotions(cleaned_review)

        result = {
            "review": original_review,
            "cleaned_review": cleaned_review,
            "original_label": row.original_label,
            "sentiment": sentiment,
            "compound_score": compound,
            "dominant_emotion": dominant_emotion,
            "detected_emotions": ", ".join(
                detected_emotions
            )
        }

        result.update(emotion_scores)

        results.append(result)

    return pd.DataFrame(results)


# --------------------------------------------------
# GENERATE REPORTS
# --------------------------------------------------

def generate_reports(results):

    total_reviews = len(results)

    # Sentiment distribution

    sentiment_summary = (
        results["sentiment"]
        .value_counts()
        .reindex(
            ["Positive", "Negative", "Neutral"],
            fill_value=0
        )
        .rename_axis("sentiment")
        .reset_index(name="review_count")
    )

    sentiment_summary["percentage"] = (
        sentiment_summary["review_count"]
        / total_reviews * 100
    ).round(2)

    sentiment_summary.to_csv(
        REPORT_DIR / "sentiment_summary.csv",
        index=False
    )

    # Emotion distribution

    emotion_records = []

    for emotion in EMOTIONS:

        review_count = (
            results[emotion] > 0
        ).sum()

        emotion_records.append({
            "emotion": emotion,
            "review_count": int(review_count),
            "percentage": round(
                review_count / total_reviews * 100,
                2
            ),
            "total_word_matches": int(
                results[emotion].sum()
            )
        })

    emotion_summary = pd.DataFrame(
        emotion_records
    ).sort_values(
        "review_count",
        ascending=False
    )

    emotion_summary.to_csv(
        REPORT_DIR / "emotion_summary.csv",
        index=False
    )

    # Dominant emotion

    dominant_summary = (
        results["dominant_emotion"]
        .value_counts()
        .rename_axis("dominant_emotion")
        .reset_index(name="review_count")
    )

    dominant_summary.to_csv(
        REPORT_DIR / "dominant_emotion_summary.csv",
        index=False
    )

    # Complete review-level results

    results.to_csv(
        REPORT_DIR / "analyzed_reviews.csv",
        index=False,
        encoding="utf-8-sig"
    )

    # Compare predictions with original dataset labels.
    # Original labels: 0 = Negative, 1 = Positive.

    labeled_results = results[
        results["sentiment"].isin(
            ["Positive", "Negative"]
        )
    ].copy()

    labeled_results["predicted_label"] = (
        labeled_results["sentiment"]
        .map({
            "Negative": 0,
            "Positive": 1
        })
    )

    if not labeled_results.empty:

        accuracy = (
            labeled_results["predicted_label"]
            == labeled_results["original_label"]
        ).mean() * 100

        comparison = pd.DataFrame([{
            "evaluated_reviews": len(labeled_results),
            "matching_predictions": int(
                (
                    labeled_results["predicted_label"]
                    == labeled_results["original_label"]
                ).sum()
            ),
            "accuracy_percentage": round(
                accuracy,
                2
            )
        }])

        comparison.to_csv(
            REPORT_DIR / "model_comparison.csv",
            index=False
        )

    return sentiment_summary, emotion_summary


# --------------------------------------------------
# MAIN FUNCTION
# --------------------------------------------------

def main():

    print("=" * 60)
    print("AMAZON REVIEW SENTIMENT AND EMOTION ANALYSIS")
    print("=" * 60)

    print("\nLoading dataset...")

    reviews = load_reviews(DATA_PATH)

    print(
        f"Total reviews loaded: {len(reviews)}"
    )

    print("\nAnalyzing reviews...")

    results = analyze_reviews(reviews)

    print("\nGenerating reports...")

    sentiment_summary, emotion_summary = (
        generate_reports(results)
    )

    print("\nSENTIMENT DISTRIBUTION")

    print(
        sentiment_summary.to_string(index=False)
    )

    print("\nEMOTION DISTRIBUTION")

    print(
        emotion_summary.to_string(index=False)
    )

    print("\nAnalysis completed successfully!")

    print(
        f"\nReports saved at: {REPORT_DIR}"
    )


if __name__ == "__main__":
    main()
