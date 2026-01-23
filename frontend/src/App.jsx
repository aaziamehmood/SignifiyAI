import React from "react";
import { useRef } from "react";
import Navbar from "./components/Navbar";
import HeroSection from "./components/HeroSection";
import SecondSection from "./components/SecondSection";
import "./styles/HeroSection.css";
import "./styles/Navbar.css";
import "./styles/SecondSection.css";
import Footer from "./components/Footer";

const App = () => {
  const secondSectionRef = useRef(null);

  const scrollToSecondSection = () => {
    secondSectionRef.current.scrollIntoView({ behavior: "smooth" });
  };

  return (
    <>
      <Navbar scrollToSecondSection={scrollToSecondSection} />
      <HeroSection />
      <div ref={secondSectionRef}>
        <SecondSection />
      </div>
      <Footer />
    </>
  );
};

export default App;
