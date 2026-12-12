import { useState } from "react";
import { Link } from "react-router-dom";
import { useAuth } from "../useAuth";

function Customers() {
    const { user, loading: checkingAccount, login, register } = useAuth();
    const [isRegistering, setIsRegistering] = useState(false);
    const [form, setForm] = useState({ name: "", email: "", password: "" });
    const [error, setError] = useState("");
    const [submitting, setSubmitting] = useState(false);

    function updateForm(event) {
        setForm({ ...form, [event.target.name]: event.target.value });
    }

    async function handleSubmit(event) {
        event.preventDefault();
        setError("");
        setSubmitting(true);
        try {
            if (isRegistering) {
                await register(form);
            } else {
                await login({ email: form.email, password: form.password });
            }
        } catch (requestError) {
            setError(requestError.message);
        } finally {
            setSubmitting(false);
        }
    }

    if (checkingAccount) {
        return <main className="page-shell"><p>Checking your account…</p></main>;
    }

    return (
        <main className="page-shell account-page">
            {user ? (
                <section className="account-card">
                    <span className="eyebrow">CUSTOMER ACCOUNT</span>
                    <h2>Welcome, {user.name}</h2>
                    <p>You are signed in as {user.email}.</p>
                    <Link className="button-link" to="/materials">Start an order</Link>
                </section>
            ) : (
                <section className="account-card">
                    <span className="eyebrow">{isRegistering ? "CREATE AN ACCOUNT" : "CUSTOMER ACCOUNT"}</span>
                    <h2>{isRegistering ? "Join Mayuge Hardware" : "Welcome back"}</h2>
                    <p className="section-intro">
                        {isRegistering
                            ? "Create an account to order construction materials and track your requests."
                            : "Sign in to place an order and view your order history."}
                    </p>
                    <form className="form-stack" onSubmit={handleSubmit}>
                        {isRegistering && (
                            <>
                                <label htmlFor="account-name">Full name</label>
                                <input
                                    id="account-name"
                                    name="name"
                                    value={form.name}
                                    onChange={updateForm}
                                    autoComplete="name"
                                    maxLength="150"
                                    required
                                />
                            </>
                        )}
                        <label htmlFor="account-email">Email address</label>
                        <input
                            id="account-email"
                            name="email"
                            type="email"
                            value={form.email}
                            onChange={updateForm}
                            autoComplete="email"
                            required
                        />
                        <label htmlFor="account-password">Password</label>
                        <input
                            id="account-password"
                            name="password"
                            type="password"
                            value={form.password}
                            onChange={updateForm}
                            autoComplete={isRegistering ? "new-password" : "current-password"}
                            minLength="8"
                            required
                        />
                        {error && <p className="form-error" role="alert">{error}</p>}
                        <button className="primary-button" type="submit" disabled={submitting}>
                            {submitting ? "Please wait…" : isRegistering ? "Create account" : "Sign in"}
                        </button>
                    </form>
                    <p className="form-switch">
                        {isRegistering ? "Already have an account?" : "New to Mayuge Hardware?"}{" "}
                        <button
                            type="button"
                            className="text-button"
                            onClick={() => {
                                setIsRegistering(!isRegistering);
                                setError("");
                            }}
                        >
                            {isRegistering ? "Sign in" : "Create an account"}
                        </button>
                    </p>
                </section>
            )}
        </main>
    );
}
export default Customers;