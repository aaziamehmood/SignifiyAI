# backend/gesture_detection/detect_core.py, only detection logic, no webcam handling
import cv2
import mediapipe as mp
import joblib
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

label_to_word = {
    "hello": "Hello",
    "yes": "yes",
    "no": "no",
    "thankyou": "thank you",
    "friend": "friend",
    "my": "my",
    "like": "like",
    "help": "help",
    "eat/food/drink": "eat/food/drink",
    "wait": "wait",
    "welcome": "welcome",
    "good": "good",
    "you": "you",
    "i/me": "i",
    "need": "need",
    "water": "water",
    "who": "who",
    "where": "where",
    "today": "today",
    "tomorrow": "tomorrow",
    "come": "come",
    "go": "go",
}

min_stable_frames = 7
cooldown_frames = 15

# MediaPipe
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

# Model
model = joblib.load(os.path.join(BASE_DIR, "../models/gesture_model.pkl"))
encoder = joblib.load(os.path.join(BASE_DIR, "../models/label_encoder.pkl"))

num_landmarks = 21
max_hands = 2

def init_state():
    return {
        "current_tokens": [],
        "current_text": "",
        "final_sentence": "",
        "last_label": "None",
        "same_count": 0,
        "cooldown": 0,
    }

def fix_grammar(tokens):
    """
    Turn raw token list into a nicer sentence using simple patterns.
    Uses current vocabulary:
    hello, thank you, friend, my, like, help, eat/food/drink,
    good, you, i, need, water, who, where, today, tomorrow, come, go, yes, no, wait, welcome.
    """
    if not tokens:
        return tokens

    low = [t.lower() for t in tokens]

    # 1-word sentences
    if low == ["hello"]:
        return ["Hello."]
    if low == ["thank you"] or low == ["thankyou"]:
        return ["Thank", "you."]
    if low == ["welcome"]:
        return ["You", "are", "welcome."]
    if low == ["yes"]:
        return ["Yes."]
    if low == ["no"]:
        return ["No."]

    # 2-word patterns
    if low == ["hello", "friend"]:
        return ["Hello,", "friend."]
    if low == ["hello", "my", "friend"]:
        return ["Hello,", "my", "friend."]

    if low == ["you", "good"]:
        return ["You", "are", "good."]
    if low == ["my", "friend"]:
        return ["My", "friend."]

    if low == ["i", "need"]:
        return ["I", "need", "."]

    if low == ["need", "water"]:
        return ["I", "need", "water."]

    if low == ["i", "water"] or low == ["i", "need", "water"]:
        return ["I", "need", "water."]

    # 3–4 word patterns

    # I like you
    if low == ["i", "like", "you"]:
        return ["I", "like", "you."]

    # I do not like you
    if low == ["i", "no", "like", "you"]:
        return ["I", "do", "not", "like", "you."]

    # I like my friend
    if low == ["i", "like", "my", "friend"]:
        return ["I", "like", "my", "friend."]

    # you help i  -> You help me.
    if low == ["you", "help", "i"] or low == ["you", "help", "i/me"]:
        return ["You", "help", "me."]

    # you help friend -> You help my friend.
    if low == ["you", "help", "friend"]:
        return ["You", "help", "my", "friend."]

    # you wait -> You should wait.
    if low == ["you", "wait"]:
        return ["You", "should", "wait."]

    # my friend good -> My friend is good.
    if low == ["my", "friend", "good"]:
        return ["My", "friend", "is", "good."]

    # you like my friend
    if low == ["you", "like", "my", "friend"]:
        return ["You", "like", "my", "friend."]

    # Time phrases
    if low == ["i", "come", "today"]:
        return ["I", "will", "come", "today."]

    if low == ["i", "come", "tomorrow"]:
        return ["I", "will", "come", "tomorrow."]

    if low == ["you", "come", "today"]:
        return ["You", "will", "come", "today."]

    if low == ["you", "go", "today"]:
        return ["You", "will", "go", "today."]

    if low == ["i", "go", "today"]:
        return ["I", "will", "go", "today."]

    # Questions
    if low == ["who", "you"]:
        return ["Who", "are", "you?"]

    if low == ["where", "you"]:
        return ["Where", "are", "you?"]

    if low == ["where", "my", "friend"]:
        return ["Where", "is", "my", "friend?"]

    if low == ["where", "water"]:
        return ["Where", "is", "water?"]

    # Generic 2-token rule: you X -> You are X.
    if len(low) == 2 and low[0] == "you":
        return ["You", "are", tokens[1] + "."]

    # Fallback: just capitalize first token and add a period.
    out = tokens[:]
    out[0] = out[0].capitalize()
    if not out[-1].endswith("."):
        out[-1] = out[-1] + "."
    return out


def process_frame(frame, state):
    """
    frame: BGR image from cv2.VideoCapture
    state: mutable dict from init_state()
    returns: updated_state, predicted_label
    """
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame_rgb)

    landmarks = [0.0] * (num_landmarks * 3 * max_hands)
    hand_count = 0

    if results.multi_hand_landmarks:
        hand_count = len(results.multi_hand_landmarks)

        for idx, hand in enumerate(results.multi_hand_landmarks):
            if idx >= max_hands:
                break

            mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

            handedness = "Right"
            if results.multi_handedness and idx < len(results.multi_handedness):
                handedness = results.multi_handedness[idx].classification[0].label

            wrist = hand.landmark[0]
            wx, wy, wz = wrist.x, wrist.y, wrist.z

            start = idx * num_landmarks * 3
            for lm_idx, lm in enumerate(hand.landmark):
                x, y, z = lm.x - wx, lm.y - wy, lm.z - wz
                if handedness == "Left":
                    x = -x
                landmarks[start + lm_idx * 3:start + lm_idx * 3 + 3] = [x, y, z]

    features = [hand_count] + landmarks

    predicted_label = "None"
    if hand_count > 0:
        X = np.array(features, dtype=np.float32).reshape(1, -1)
        pred = model.predict(X)
        predicted_label = encoder.inverse_transform(pred)[0]

    # stability
    if predicted_label == state["last_label"]:
        state["same_count"] += 1
    else:
        state["same_count"] = 1
        state["last_label"] = predicted_label

    if state["cooldown"] > 0:
        state["cooldown"] -= 1

    if (
        predicted_label != "None"
        and state["same_count"] >= min_stable_frames
        and state["cooldown"] == 0
    ):
        key_lbl = predicted_label.lower()
        word = label_to_word.get(key_lbl)
        if word:
            state["current_tokens"].append(word)
            state["current_text"] = " ".join(state["current_tokens"]) + " "
            state["cooldown"] = cooldown_frames

    
    # draw only one line: Sign detected: {final_sentence}
    display = state.get("final_sentence", "")
    if display:
        text = f"Sign detected: {display}"
    else:
        text = "Sign detected: "
    cv2.putText(
        frame,
        text,
        (10, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2,
    )


    return state, predicted_label
