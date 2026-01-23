# backend/server.py, owns the webcam feed and serves processed text
from flask import Flask, Response, jsonify
from flask_cors import CORS
import cv2
from gesture_detection import detect_core

app = Flask(__name__)
CORS(app)

state = detect_core.init_state()
latest_text = ""
camera_on = True  

@app.route("/video-feed")
def video_feed():
    def generate():
        global state, latest_text, camera_on
        camera_on = True 
        state = detect_core.init_state() 
        latest_text = ""
        cap = cv2.VideoCapture(0)
        while camera_on:
            ret, frame = cap.read()
            if not ret:
                continue

            state, _ = detect_core.process_frame(frame, state)

            # update text for frontend
            if state["current_tokens"]:
                fixed = detect_core.fix_grammar(state["current_tokens"])
                state["final_sentence"] = " ".join(fixed)
                latest_text = state["final_sentence"]
            else:
                latest_text = ""
            ok, buffer = cv2.imencode(".jpg", frame)
            if not ok:
                continue
            yield (
                b"--frame\r\n"
                b"Content-Type: image/jpeg\r\n\r\n" + buffer.tobytes() + b"\r\n"
            )
        cap.release()
    return Response(
        generate(),
        mimetype="multipart/x-mixed-replace; boundary=frame",
    )
    
@app.route("/clear-all", methods=["POST"])
def clear_all():
    global state, latest_text
    state = detect_core.init_state()
    latest_text = ""
    return jsonify({"status": "cleared"})


@app.route("/backspace-word", methods=["POST"])
def backspace_word():
    global state, latest_text
    if state["current_tokens"]:
        state["current_tokens"].pop()
        state["current_text"] = " ".join(state["current_tokens"])
        if state["current_text"]:
            state["current_text"] += " "
    # recompute final sentence if needed
    if state["current_tokens"]:
        fixed = detect_core.fix_grammar(state["current_tokens"])
        state["final_sentence"] = " ".join(fixed)
        latest_text = state["final_sentence"]
    else:
        state["final_sentence"] = ""
        latest_text = ""
    return jsonify({"status": "backspaced", "text": latest_text})


@app.route("/new-sentence", methods=["POST"])
def new_sentence():
    global state, latest_text
    state["current_tokens"] = []
    state["current_text"] = ""
    state["final_sentence"] = ""
    latest_text = ""
    return jsonify({"status": "new"})




@app.route("/stop-camera", methods=["POST"])
def stop_camera():
    global camera_on
    camera_on = False
    return jsonify({"status": "stopped"})



@app.route("/current-text")
def current_text():
    global state, latest_text
    # prefer final sentence, else partial current text
    text = latest_text
    if not text:
        text = state.get("current_text", "").strip()
    return jsonify({"text": latest_text})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
