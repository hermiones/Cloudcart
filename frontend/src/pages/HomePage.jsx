import { Link } from 'react-router-dom';

function HomePage() {
  return (
    <div className="home-page">
      <h1>Welcome to CloudCart</h1>
      <p>Your one-stop e-commerce solution.</p>
      <nav>
        <ul>
          <li><Link to="/login">Login</Link></li>
          <li><Link to="/register">Register</Link></li>
          <li><Link to="/products">Browse Products</Link></li>
        </ul>
      </nav>
    </div>
  );
}

export default HomePage;
