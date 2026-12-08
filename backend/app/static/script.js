// The frontend and backend use the same address.
// This means we can use relative API paths.
const API_BASE_URL = "";

// Store the inquiries fetched from the backend.
let allInquiries = [];

// Get the HTML elements we need.
const inquiryForm = document.getElementById("inquiryForm");
const formMessage = document.getElementById("formMessage");
const submitButton = document.getElementById("submitButton");

const inquiryList = document.getElementById("inquiryList");
const refreshButton = document.getElementById("refreshButton");
const searchInput = document.getElementById("searchInput");
const statusFilter = document.getElementById("statusFilter");


// Common function for making API requests.
async function apiRequest(path, options = {}) {
    const response = await fetch(`${API_BASE_URL}${path}`, {
        ...options,
        headers: {
            "Content-Type": "application/json",
            ...(options.headers || {})
        }
    });

    let data = {};

    try {
        data = await response.json();
    } catch {
        data = {};
    }

    if (!response.ok) {
        let errorMessage = data.detail || data.message || "Request failed.";

        if (Array.isArray(errorMessage)) {
            errorMessage = errorMessage
                .map(error => error.msg || JSON.stringify(error))
                .join(", ");
        }

        throw new Error(errorMessage);
    }

    return data;
}


// Show a message below the customer form.
function showFormMessage(message, isError = false) {
    formMessage.textContent = message;
    formMessage.className = isError
        ? "form-message error-message"
        : "form-message success-message";
}


// Submit a new customer inquiry.
inquiryForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const inquiry = {
        customer_name: document.getElementById("customerName").value.trim(),
        email: document.getElementById("customerEmail").value.trim(),
        message: document.getElementById("customerMessage").value.trim()
    };

    submitButton.disabled = true;
    submitButton.textContent = "Processing inquiry...";
    showFormMessage("Sending your inquiry for processing...");

    try {
        const result = await apiRequest("/inquiries/", {
            method: "POST",
            body: JSON.stringify(inquiry)
        });

        showFormMessage(
            result.message || "Your inquiry was submitted successfully."
        );

        inquiryForm.reset();

        // Refresh the dashboard to show the new record.
        await loadInquiries();

    } catch (error) {
        showFormMessage(error.message, true);
    } finally {
        submitButton.disabled = false;
        submitButton.textContent = "Submit inquiry";
    }
});


// Retrieve all inquiries from the backend.
async function loadInquiries() {
    inquiryList.innerHTML = '<p class="empty-state">Loading inquiries...</p>';

    try {
        const result = await apiRequest("/inquiries/");

        // The backend returns an object containing an inquiries array.
        allInquiries = result.inquiries || [];

        updateStatistics();
        renderInquiries();

    } catch (error) {
        inquiryList.textContent = `Could not load inquiries: ${error.message}`;
        inquiryList.className = "inquiry-list empty-state";
    }
}


// Update the four dashboard counters.
function updateStatistics() {
    const total = allInquiries.length;
    const newItems = allInquiries.filter(item => item.status === "New").length;
    const inProgressItems = allInquiries.filter(
        item => item.status === "In Progress"
    ).length;
    const resolvedItems = allInquiries.filter(
        item => item.status === "Resolved"
    ).length;

    document.getElementById("totalCount").textContent = total;
    document.getElementById("newCount").textContent = newItems;
    document.getElementById("progressCount").textContent = inProgressItems;
    document.getElementById("resolvedCount").textContent = resolvedItems;
}


// Escape user-entered content before putting it inside HTML.
function escapeHTML(value) {
    return String(value ?? "").replace(/[&<>"']/g, character => {
        const replacements = {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#039;"
        };

        return replacements[character];
    });
}


// Display the inquiries, applying the search and status filters.
function renderInquiries() {
    const searchTerm = searchInput.value.toLowerCase().trim();
    const selectedStatus = statusFilter.value;

    const filteredInquiries = allInquiries.filter(item => {
        const searchableText = [
            item.customer_name,
            item.email,
            item.message,
            item.category
        ].join(" ").toLowerCase();

        const matchesSearch = searchableText.includes(searchTerm);
        const matchesStatus =
            selectedStatus === "All" || item.status === selectedStatus;

        return matchesSearch && matchesStatus;
    });

    if (filteredInquiries.length === 0) {
        inquiryList.innerHTML =
            '<p class="empty-state">No matching inquiries found.</p>';
        return;
    }

    inquiryList.innerHTML = filteredInquiries.map(item => {
        const id = escapeHTML(item.id);
        const status = ["New", "In Progress", "Resolved"].includes(item.status)
            ? item.status
            : "New";

        const priorityClass = `priority-${String(item.priority || "low").toLowerCase()}`;

        return `
            <article class="inquiry-card">
                <div class="inquiry-top">
                    <div>
                        <h3>${escapeHTML(item.customer_name)}</h3>
                        <p class="inquiry-email">${escapeHTML(item.email)}</p>
                        <p class="inquiry-date">
                            Inquiry #${id} · ${escapeHTML(item.created_at || "")}
                        </p>
                    </div>
                </div>

                <p class="inquiry-message">
                    ${escapeHTML(item.message)}
                </p>

                <div class="metadata">
                    <span class="tag">
                        Category: ${escapeHTML(item.category || "Not available")}
                    </span>

                    <span class="tag ${priorityClass}">
                        Priority: ${escapeHTML(item.priority || "Not available")}
                    </span>

                    <span class="tag">
                        Status: ${escapeHTML(status)}
                    </span>
                </div>

                <div class="suggested-response">
                    <strong>Gemini AI suggested response</strong>
                    <p>${escapeHTML(item.suggested_response || "No suggestion available.")}</p>
                </div>

                <div class="card-actions">
                    <select
                        class="status-select"
                        data-id="${id}"
                        aria-label="Update status for inquiry ${id}"
                    >
                        <option value="New" ${status === "New" ? "selected" : ""}>
                            New
                        </option>
                        <option value="In Progress" ${status === "In Progress" ? "selected" : ""}>
                            In Progress
                        </option>
                        <option value="Resolved" ${status === "Resolved" ? "selected" : ""}>
                            Resolved
                        </option>
                    </select>

                    <button
                        class="delete-button"
                        data-id="${id}"
                        type="button"
                    >
                        Delete
                    </button>
                </div>
            </article>
        `;
    }).join("");
}


// Update an inquiry's status when the dropdown changes.
inquiryList.addEventListener("change", async function (event) {
    if (!event.target.classList.contains("status-select")) {
        return;
    }

    const inquiryId = event.target.dataset.id;
    const newStatus = event.target.value;

    try {
        await apiRequest(`/inquiries/${inquiryId}/status`, {
            method: "PUT",
            body: JSON.stringify({ status: newStatus })
        });

        await loadInquiries();

    } catch (error) {
        alert(`Could not update status: ${error.message}`);
        await loadInquiries();
    }
});


// Delete an inquiry when the delete button is clicked.
inquiryList.addEventListener("click", async function (event) {
    if (!event.target.classList.contains("delete-button")) {
        return;
    }

    const inquiryId = event.target.dataset.id;

    const confirmed = confirm(
        `Are you sure you want to delete inquiry #${inquiryId}?`
    );

    if (!confirmed) {
        return;
    }

    try {
        await apiRequest(`/inquiries/${inquiryId}`, {
            method: "DELETE"
        });

        await loadInquiries();

    } catch (error) {
        alert(`Could not delete inquiry: ${error.message}`);
    }
});


// Dashboard controls.
refreshButton.addEventListener("click", loadInquiries);
searchInput.addEventListener("input", renderInquiries);
statusFilter.addEventListener("change", renderInquiries);


// Load existing records when the page first opens.
loadInquiries();