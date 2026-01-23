
const HeroSection = () => {
  return (
    <section className="hero">
      <div className="hero-inner">
        <div className="hero-main">
          <div className="hero-copy">
            <span className="hero-kicker">Sign language to Text & Speech</span>
            <h1>Turn your signs into voice.</h1>
            <p>
              SignifyAI translates sign language into clear text and speech in real time,
              so conversations feel natural again.
            </p>
            <div className="hero-actions">
              <a href="#try" className="hero-cta">
                Try the live demo
              </a>
              <button className="hero-secondary">How it works</button>
            </div>
          </div>

          <div className="hero-visual">
            <div className="hero-gesture">
              <div className="gesture-circle">
                <span className="gesture-emoji">🤟</span>
              </div>
              <p className="gesture-caption">From gestures to clear speech.</p>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default HeroSection;
