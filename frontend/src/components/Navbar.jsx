import logo from '../assets/images/logo3.jpg'

const Navbar = ({ scrollToSecondSection }) => {
  return (
    <nav className="navbar">
      <div className="nav-content">
        <img src={logo} alt="Logo" className='logo' />
        <div className="nav-left">
          <h1>SignifyAI</h1>
        </div>
        <div className="nav-center">
          <ul className="nav-links">
            <li><a href="#home">Home</a></li>
            <li><a href="#services">Features</a></li>
            <li><a href="#contact">Contact</a></li>
          </ul>
        </div>
        <button className="get-started"  onClick={scrollToSecondSection}>
          <span>+</span> Get Started
        </button>
      </div>
    </nav>
  );
};

export default Navbar;