import { useEffect, useState } from "react";
import {
    getCurrentUser,
    loginCustomer,
    logoutCustomer,
    registerCustomer,
} from "./services/api";
import AuthContext from "./auth-context";

export function AuthProvider({ children }) {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        getCurrentUser()
            .then(({ user: currentUser }) => setUser(currentUser))
            .catch(() => setUser(null))
            .finally(() => setLoading(false));
    }, []);

    async function login(credentials) {
        const result = await loginCustomer(credentials);
        setUser(result.user);
    }

    async function register(account) {
        const result = await registerCustomer(account);
        setUser(result.user);
    }

    async function logout() {
        await logoutCustomer();
        setUser(null);
    }

    return (
        <AuthContext.Provider value={{ user, loading, login, register, logout }}>
            {children}
        </AuthContext.Provider>
    );
}
