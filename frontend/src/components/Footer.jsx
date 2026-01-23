import React from "react";
import "../styles/Footer.css";

const Footer = () => {
  return (
    <footer className="site-footer">
      <div className="footer-inner">
        <div className="footer-brand">
          <div className="footer-logo-mark">S</div>
          <div>
            <div className="footer-logo-text">SignifyAI</div>
            <p className="footer-tagline">Turn your signs into voice.</p>
          </div>
        </div>

        <div className="footer-links">
          <a href="#features">Features</a>
          <a href="#try">Live demo</a>
          <a href="#contact">Contact</a>
        </div>

        <div className="footer-meta">
          <p>© {new Date().getFullYear()} SignifyAI. All rights reserved.</p>
        </div>
      </div>
    </footer>
  );
};

export default Footer;
