import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { useAuth } from "../useAuth";
import { createOrder, getMaterials, getOrders } from "../services/api";

function Materials() {
    const { user, loading: checkingAccount } = useAuth();
    const [materials, setMaterials] = useState([]);
    const [loadingMaterials, setLoadingMaterials] = useState(true);
    const [quantities, setQuantities] = useState({});
    const [ordersForUser, setOrdersForUser] = useState(null);
    const [submitting, setSubmitting] = useState(false);
    const [error, setError] = useState("");
    const [success, setSuccess] = useState("");

    useEffect(() => {
        getMaterials()
            .then(setMaterials)
            .catch((requestError) => setError(requestError.message))
            .finally(() => setLoadingMaterials(false));
    }, []);

    useEffect(() => {
        if (!user) {
            return;
        }
        getOrders()
            .then((data) => setOrdersForUser({ userId: user.id, data }))
            .catch((requestError) => {
                setError(requestError.message);
                setOrdersForUser({ userId: user.id, data: [] });
            });
    }, [user]);

    const orders = user && ordersForUser?.userId === user.id ? ordersForUser.data : null;

    function updateQuantity(material, value) {
        setQuantities({ ...quantities, [material]: value });
    }

    async function handleSubmit(event) {
        event.preventDefault();
        setError("");
        setSuccess("");
        const items = materials
            .filter(({ code }) => Number(quantities[code]) > 0)
            .map(({ code }) => ({ material: code, quantity: Number(quantities[code]) }));

        if (!items.length) {
            setError("Enter a quantity for at least one material.");
            return;
        }

        setSubmitting(true);
        try {
            const order = await createOrder(items);
            setOrdersForUser({
                userId: user.id,
                data: [order, ...(orders || [])],
            });
            setQuantities({});
            setSuccess(`Order #${order.id} placed successfully.`);
        } catch (requestError) {
            setError(requestError.message);
        } finally {
            setSubmitting(false);
        }
    }

    if (checkingAccount) {
        return <main className="page-shell"><p>Checking your account…</p></main>;
    }

    const materialGroups = materials.reduce((groups, material) => {
        if (!groups[material.name]) {
            groups[material.name] = [];
        }
        groups[material.name].push(material);
        return groups;
    }, {});

    return (
        <main className="page-shell">
            <div className="page-heading">
                <div>
                    <span className="eyebrow">MAYUGE HARDWARE</span>
                    <h2>Order construction materials</h2>
                    <p className="section-intro">Choose the materials and quantities you need. We’ll confirm your order with you.</p>
                </div>
            </div>

            {!user ? (
                <section className="notice-card">
                    <h3>Sign in to place an order</h3>
                    <p>Create an account or sign in to save orders and check their status.</p>
                    <Link className="button-link" to="/account">Sign in or register</Link>
                </section>
            ) : (
                <>
                    <form className="order-form" onSubmit={handleSubmit}>
                        {loadingMaterials ? (
                            <p>Loading available materials…</p>
                        ) : (
                            <div className="material-grid">
                                {Object.entries(materialGroups).map(([name, varieties]) => (
                                    <article className="material-card" key={name}>
                                        <div className="material-icon" aria-hidden="true">
                                            {name.charAt(0)}
                                        </div>
                                        <h3>{name}</h3>
                                        <p>{varieties[0].description}</p>
                                        <div className="variety-list">
                                            {varieties.map((material) => (
                                                <div className="variety-row" key={material.code}>
                                                    <label htmlFor={`quantity-${material.code}`}>
                                                        {material.variety}
                                                        <span> · {material.unit}</span>
                                                    </label>
                                                    <input
                                                        id={`quantity-${material.code}`}
                                                        type="number"
                                                        min="0"
                                                        step="1"
                                                        value={quantities[material.code] || ""}
                                                        onChange={(event) => updateQuantity(material.code, event.target.value)}
                                                        placeholder="Qty"
                                                        aria-label={`${material.name} ${material.variety} quantity in ${material.unit}`}
                                                    />
                                                </div>
                                            ))}
                                        </div>
                                    </article>
                                ))}
                            </div>
                        )}
                        {error && <p className="form-error" role="alert">{error}</p>}
                        {success && <p className="form-success" role="status">{success}</p>}
                        <button className="primary-button" type="submit" disabled={submitting || loadingMaterials || !materials.length}>
                            {submitting ? "Placing order…" : "Place order"}
                        </button>
                    </form>

                    <section className="orders-section">
                        <div className="section-heading">
                            <div>
                                <span className="eyebrow">YOUR ACCOUNT</span>
                                <h2>Recent orders</h2>
                            </div>
                        </div>
                        {orders === null ? (
                            <p>Loading your orders…</p>
                        ) : orders.length ? (
                            <div className="orders-list">
                                {orders.map((order) => (
                                    <article className="order-card" key={order.id}>
                                        <div className="order-summary">
                                            <strong>Order #{order.id}</strong>
                                            <span className={`status-badge status-${order.status}`}>{order.status}</span>
                                            <time dateTime={order.created_at}>
                                                {new Date(order.created_at).toLocaleDateString()}
                                            </time>
                                        </div>
                                        <ul>
                                            {order.items.map((item) => (
                                                    <li key={item.material}>{item.quantity} × {item.material_display}</li>
                                            ))}
                                        </ul>
                                    </article>
                                ))}
                            </div>
                        ) : (
                            <p className="empty-state">You haven’t placed an order yet.</p>
                        )}
                    </section>
                </>
            )}
        </main>
    );
}
export default Materials;