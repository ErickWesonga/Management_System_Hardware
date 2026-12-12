const API_URL = "/api";

async function getCsrfToken() {
    const response = await fetch(`${API_URL}/csrf/`, {
        credentials: "same-origin",
    });
    if (!response.ok) {
        throw new Error("Could not start a secure session. Please try again.");
    }
    const data = await response.json();
    return data.csrfToken;
}

function getErrorMessage(data, fallback) {
    if (typeof data?.detail === "string") {
        return data.detail;
    }
    if (data && typeof data === "object") {
        const messages = Object.values(data).flatMap((value) =>
            Array.isArray(value) ? value : [value]
        );
        if (messages.length) {
            return messages.join(" ");
        }
    }
    return fallback;
}

async function request(path, { method = "GET", body } = {}) {
    const headers = {};
    if (body !== undefined) {
        headers["Content-Type"] = "application/json";
    }
    if (method !== "GET") {
        headers["X-CSRFToken"] = await getCsrfToken();
    }

    const response = await fetch(`${API_URL}${path}`, {
        method,
        credentials: "same-origin",
        headers,
        body: body === undefined ? undefined : JSON.stringify(body),
    });
    if (response.status === 204) {
        return null;
    }

    const data = await response.json();
    if (!response.ok) {
        throw new Error(getErrorMessage(data, "The request could not be completed."));
    }
    return data;
}

export async function registerCustomer(account) {
    return request("/auth/register/", { method: "POST", body: account });
}

export async function loginCustomer(credentials) {
    return request("/auth/login/", { method: "POST", body: credentials });
}

export async function getCurrentUser() {
    return request("/auth/me/");
}

export async function logoutCustomer() {
    return request("/auth/logout/", { method: "POST" });
}

export async function getOrders() {
    return request("/orders/");
}

export async function getMaterials() {
    return request("/materials/");
}

export async function createOrder(items) {
    return request("/orders/", { method: "POST", body: { items } });
}

export async function sendContactMessage(formData) {
    return request("/contact/", { method: "POST", body: formData });
}
