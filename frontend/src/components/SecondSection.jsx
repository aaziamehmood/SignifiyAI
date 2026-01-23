// frontend/src/components/SecondSection.jsx
import React, { useState } from "react";
import "../styles/SecondSection.css";

const SecondSection = () => {
  const [translatedText, setTranslatedText] = useState("");
  const [pollingId, setPollingId] = useState(null);
  const [showVideo, setShowVideo] = useState(false);

  const handleStart = async () => {
    if (pollingId) return;
    const id = setInterval(async () => {
      try {
        const res = await fetch("http://127.0.0.1:5000/current-text");
        const data = await res.json();
        console.log("BACKEND TEXT:", data.text);
        setTranslatedText(data.text || "");
      } catch (e) {
        console.error(e);
      }
    }, 1000);
    setPollingId(id);
    setShowVideo(true);
  };

  const handleStop = async () => {
    if (pollingId) {
      clearInterval(pollingId);
      setPollingId(null);
    }
    try {
      await fetch("http://127.0.0.1:5000/stop-camera", { method: "POST" });
    } catch (e) {
      console.error(e);
    }
    setShowVideo(false);
  };

  const handleClearAll = async () => {
    try {
      await fetch("http://127.0.0.1:5000/clear-all", { method: "POST" });
      setTranslatedText("");
    } catch (e) {
      console.error(e);
    }
  };

  const handleNewSentence = async () => {
    try {
      await fetch("http://127.0.0.1:5000/new-sentence", { method: "POST" });
      setTranslatedText("");
    } catch (e) {
      console.error(e);
    }
  };

  const handleBackspaceWord = async () => {
    try {
      const res = await fetch("http://127.0.0.1:5000/backspace-word", {
        method: "POST",
      });
      const data = await res.json();
      setTranslatedText(data.text || "");
    } catch (e) {
      console.error(e);
    }
  };

  const speakText = (text) => {
    if (!text) return;
    const utterance = new SpeechSynthesisUtterance(text);
    speechSynthesis.speak(utterance);
  };

  return (
    <section id="try" className="second-section">
      <div className="section-inner">
        <div className="sec-left">
          <div className="sec-header">
            <h2>Ready to talk?</h2>
            <p>Click start to detect your signs in real time.</p>
          </div>

          <div className="btn-row">
            <button
              className={`primary-btn ${pollingId ? "disabled" : ""}`}
              onClick={handleStart}
              disabled={!!pollingId}
            >
              🎥 Start
            </button>
            <button className="ghost-btn" onClick={handleStop}>
              ✋ Stop
            </button>
            <button className="chip-btn" onClick={handleNewSentence}>
              New sentence
            </button>
            <button className="chip-btn" onClick={handleBackspaceWord}>
              Backspace word 
            </button>
            <button className="chip-btn danger" onClick={handleClearAll}>
              Clear all 
            </button>
          </div>

          <div className="video-wrapper">
            {showVideo ? (
              <img
                className="video-feed"
                src="http://127.0.0.1:5000/video-feed"
                alt="Gesture Detection"
              />
            ) : (
              <div className="video-placeholder">
                <span>Camera preview will appear here.</span>
              </div>
            )}
          </div>
        </div>

        <div className="sec-right">
          <h3>Detected Sign → Text</h3>
          <div className="text-output">
            {translatedText || "Your detected text will appear here."}
          </div>
          <button
            className="speech-btn"
            onClick={() => speakText(translatedText)}
            disabled={!translatedText}
          >
            🔊 Speak
          </button>
        </div>
      </div>
    </section>
  );
};

export default SecondSection;
