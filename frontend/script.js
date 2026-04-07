/**
 * AI Code Reviewer Frontend JavaScript
 * Handles UI interactions and API communication
 */

// Configuration
const API_BASE_URL = "http://localhost:8000";
const TOAST_DURATION = 3000;

// DOM Elements
const codeInput = document.getElementById("codeInput");
const languageSelect = document.getElementById("languageSelect");
const reviewBtn = document.getElementById("reviewBtn");
const clearBtn = document.getElementById("clearBtn");
const resultsContainer = document.getElementById("resultsContainer");
const loadingModal = new bootstrap.Modal(document.getElementById("loadingModal"));
const toast = new bootstrap.Toast(document.getElementById("toast"));

// Event Listeners
reviewBtn.addEventListener("click", reviewCode);
clearBtn.addEventListener("click", clearForm);

/**
 * Review code by sending to backend API
 */
async function reviewCode() {
    const code = codeInput.value.trim();
    const language = languageSelect.value || null;

    // Validation
    if (!code) {
        showToast("Error", "Please paste some code to review", "danger");
        return;
    }

    // Show loading modal
    loadingModal.show();

    try {
        const response = await fetchWithTimeout(`${API_BASE_URL}/review`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({
                code: code,
                language: language
            })
        }, 30000);

        if (!response.ok) {
            const error = await response.json().catch(() => null);
            throw new Error(error?.detail || "Code review failed");
        }

        const result = await response.json();
        displayResults(result);
        showToast("Success", "Code review completed!", "success");

    } catch (error) {
        console.error("Error:", error);
        if (error.name === "AbortError") {
            showToast("Error", "Code review timed out. Please try again or reduce code size.", "danger");
        } else {
            showToast("Error", error.message || "Failed to review code", "danger");
        }
    } finally {
        loadingModal.hide();
    }
}

/**
 * Fetch wrapper with timeout support
 */
async function fetchWithTimeout(resource, options = {}, timeout = 30000) {
    const controller = new AbortController();
    const id = setTimeout(() => controller.abort(), timeout);
    const response = await fetch(resource, {
        ...options,
        signal: controller.signal,
        mode: "cors"
    });
    clearTimeout(id);
    return response;
}

/**
 * Display analysis results
 */
function displayResults(data) {
    // Clear previous results
    resultsContainer.innerHTML = "";

    // Detected Language
    const langHtml = `
        <div class="alert alert-info">
            <strong><i class="bi bi-info-circle"></i> Detected Language:</strong> 
            <span class="badge bg-primary">${data.detected_language.toUpperCase()}</span>
        </div>
    `;

    // Issues
    let issuesHtml = "";
    if (data.issues.length > 0) {
        issuesHtml = "<h6 class='mt-3'><i class='bi bi-exclamation-triangle'></i> Issues Found:</h6>";
        data.issues.forEach((issue, index) => {
            const severityClass = issue.severity.toLowerCase();
            issuesHtml += `
                <div class="issue-item ${severityClass}">
                    <div class="mb-2">
                        <span class="issue-badge ${severityClass}">${issue.severity}</span>
                        <span class="badge bg-secondary">${issue.issue_type}</span>
                        ${issue.line_number ? `<span class="text-muted">Line ${issue.line_number}</span>` : ""}
                    </div>
                    <div>
                        <strong>${issue.description}</strong>
                        <p class="text-muted mt-2">${issue.explanation}</p>
                    </div>
                </div>
            `;
        });
    } else {
        issuesHtml = '<div class="alert alert-success"><i class="bi bi-check-circle"></i> No issues found!</div>';
    }

    // Combine HTML
    resultsContainer.innerHTML = langHtml + issuesHtml;

    // Display detailed analysis
    displayDetailedAnalysis(data);
}

/**
 * Display detailed analysis in tabs
 */
function displayDetailedAnalysis(data) {
    // Summary
    const summaryText = document.getElementById("summaryText");
    summaryText.innerHTML = `
        <div class="card">
            <div class="card-body">
                <p>${data.summary}</p>
                <div class="mt-3">
                    <strong>Code Quality:</strong> 
                    <span class="badge ${data.is_valid_code ? 'bg-success' : 'bg-danger'}">
                        ${data.is_valid_code ? 'Valid' : 'Invalid'}
                    </span>
                </div>
            </div>
        </div>
    `;

    // Improved Code
    const improvedCode = document.getElementById("improvedCode");
    improvedCode.innerHTML = `<code class="language-${languageSelect.value || data.detected_language}">${escapeHtml(data.improved_code)}</code>`;
    // Highlight the code
    hljs.highlightElement(improvedCode.querySelector("code"));

    // Suggestions
    const suggestionsList = document.getElementById("suggestionsList");
    if (data.suggestions.length > 0) {
        let suggestionsHtml = "";
        data.suggestions.forEach(suggestion => {
            suggestionsHtml += `
                <div class="suggestion-item">
                    <i class="bi bi-star-fill"></i>
                    <span>${suggestion}</span>
                </div>
            `;
        });
        suggestionsList.innerHTML = suggestionsHtml;
    } else {
        suggestionsList.innerHTML = '<p class="text-muted">No additional suggestions</p>';
    }
}

/**
 * Clear form
 */
function clearForm() {
    codeInput.value = "";
    languageSelect.value = "";
    resultsContainer.innerHTML = `
        <div class="results-placeholder text-center text-muted py-5">
            <i class="bi bi-inbox" style="font-size: 3rem; opacity: 0.5;"></i>
            <p class="mt-3">Results will appear here after code review</p>
        </div>
    `;
    document.getElementById("summaryText").innerHTML = '<div class="text-muted">No analysis yet</div>';
    document.getElementById("improvedCode").innerHTML = '<code>No improved code yet</code>';
    document.getElementById("suggestionsList").innerHTML = '<div class="text-muted">No suggestions yet</div>';
}

/**
 * Show toast notification
 */
function showToast(title, message, type = "info") {
    const toastElement = document.getElementById("toast");
    const toastTitle = document.getElementById("toastTitle");
    const toastMessage = document.getElementById("toastMessage");

    toastTitle.textContent = title;
    toastMessage.textContent = message;

    // Set toast type color
    toastElement.className = `toast border-${type}`;
    toastTitle.className = `me-auto text-${type}`;

    toast.show();

    // Auto-hide after duration
    setTimeout(() => {
        toast.hide();
    }, TOAST_DURATION);
}

/**
 * Escape HTML special characters
 */
function escapeHtml(text) {
    const map = {
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;"
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

/**
 * Auto-detect language functionality
 */
codeInput.addEventListener("change", async function() {
    if (languageSelect.value === "") {
        // Auto-detect is not manually triggered, just for display
        // The backend will auto-detect during review
    }
});

// Initialize tooltips if Bootstrap tooltips are used
document.addEventListener("DOMContentLoaded", function() {
    console.log("AI Code Reviewer loaded successfully");
    console.log("API Base URL:", API_BASE_URL);
});
