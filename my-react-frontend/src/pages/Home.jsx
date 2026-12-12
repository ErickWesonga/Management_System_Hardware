import { Link } from "react-router-dom";

function Home() {
    return (
        <main className="page-shell hero">
            <div className="hero-copy">
                <span className="eyebrow">YOUR LOCAL BUILDING SUPPLIER</span>
                <h2>Everything you need to build, in one place.</h2>
                <p>Order quality construction materials from Mayuge Hardware. Choose what you need, tell us the quantity, and we’ll take it from there.</p>
                <div className="hero-actions">
                    <Link className="button-link" to="/materials">Browse materials</Link>
                    <Link className="secondary-link" to="/account">Customer sign in</Link>
                </div>
            </div>
            <div className="hero-aside">
                <span>01</span>
                <strong>Choose your materials</strong>
                <p>Order cement and iron sheets in the quantities your project needs.</p>
                <span>02</span>
                <strong>We confirm your order</strong>
                <p>Our team will follow up to confirm availability and delivery details.</p>
            </div>
        </main>
    );
}
export default Home;