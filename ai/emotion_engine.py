EMOTION_KEYWORDS = {

    "sad": [
        "sad",
        "cry",
        "depressed",
        "alone"
    ],

    "stressed": [
        "stress",
        "exam",
        "pressure"
    ],

    "anxious": [
        "anxiety",
        "panic",
        "worried"
    ],

    "happy": [
        "happy",
        "good",
        "great"
    ]
}


def detect_emotion(message):

    text = message.lower()

    for emotion, keywords in EMOTION_KEYWORDS.items():

        for word in keywords:

            if word in text:
                return emotion

    return "neutral"