import { Link } from "react-router-dom";
import { useAuth } from "../useAuth";

function Navbar () {
    const { user, loading, logout } = useAuth();

    return (
        <nav>
            <div className="nav-links">
                <Link to="/">Home</Link>
                <Link to="/materials">Order materials</Link>
                <Link to="/account">{user ? "My account" : "Login / Register"}</Link>
                <Link to="/contact">Contact</Link>
                {user?.is_staff && <a href="/admin/">Admin orders</a>}
            </div>
            {user && (
                <div className="nav-user">
                    <span>{user.name}</span>
                    <button className="nav-logout" type="button" onClick={logout}>
                        Sign out
                    </button>
                </div>
            )}
            {loading && <span className="nav-loading">Checking account…</span>}
        </nav>
    );
}
export default Navbar;