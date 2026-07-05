const API_BASE_URL = "http://127.0.0.1:8000";

const promptInput = document.getElementById("prompt");
const generateBtn = document.getElementById("generateBtn");
const loader = document.getElementById("loader");
const resultSection = document.getElementById("resultSection");
const errorBox = document.getElementById("errorBox");

const title = document.getElementById("title");
const codeBlock = document.getElementById("codeBlock");
const documentation = document.getElementById("documentation");
const exampleUsage = document.getElementById("exampleUsage");
const explanation = document.getElementById("explanation");
const references = document.getElementById("references");
const downloadBtn = document.getElementById("downloadBtn");

let generatedCode = "";

generateBtn.addEventListener("click", generateCode);

async function generateCode() {
    const prompt = promptInput.value.trim();

    if (!prompt) {
        showError("Please enter a prompt.");
        return;
    }

    hideError();
    loader.classList.remove("hidden");
    resultSection.classList.add("hidden");
    generateBtn.disabled = true;
    generateBtn.textContent = "Generating...";

    try {
        const response = await fetch(`${API_BASE_URL}/generate`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ prompt })
        });

        if (!response.ok) {
            throw new Error("Failed to generate code. Check if FastAPI backend is running.");
        }

        const data = await response.json();
        generatedCode = data.code || "";

        title.textContent = data.title || "Untitled Project";
        codeBlock.value = generatedCode;
        documentation.textContent = data.documentation || "No documentation available.";
        exampleUsage.textContent = data.example_usage || "No example usage available.";
        explanation.textContent = data.explanation || "No explanation available.";

        renderReferences(data.references || []);

        resultSection.classList.remove("hidden");
        resultSection.scrollIntoView({ behavior: "smooth" });
    } catch (error) {
        console.error(error);
        showError(error.message || "Something went wrong.");
    } finally {
        loader.classList.add("hidden");
        generateBtn.disabled = false;
        generateBtn.textContent = "Generate Code";
    }
}

function renderReferences(repositoryList) {
    references.innerHTML = "";

    if (!repositoryList.length) {
        const emptyCard = document.createElement("div");
        emptyCard.className = "repo-card";
        emptyCard.textContent = "No GitHub references found.";
        references.appendChild(emptyCard);
        return;
    }

    repositoryList.forEach(repo => {
        const card = document.createElement("div");
        card.className = "repo-card";

        const link = document.createElement("a");
        link.href = repo.url;
        link.target = "_blank";
        link.rel = "noopener noreferrer";
        link.className = "repo-link";
        link.textContent = repo.name;

        const stars = document.createElement("div");
        stars.className = "repo-stars";
        stars.textContent = `⭐ ${repo.stars || 0}`;

        const description = document.createElement("div");
        description.className = "repo-description";
        description.textContent = repo.description || "No description available.";

        card.appendChild(link);
        card.appendChild(stars);
        card.appendChild(description);
        references.appendChild(card);
    });
}

downloadBtn.addEventListener("click", () => {
    if (!generatedCode) return;

    const blob = new Blob([generatedCode], { type: "text/plain" });
    const url = URL.createObjectURL(blob);
    const anchor = document.createElement("a");

    anchor.href = url;
    anchor.download = "generated_code.py";
    document.body.appendChild(anchor);
    anchor.click();
    document.body.removeChild(anchor);
    URL.revokeObjectURL(url);
});

function showError(message) {
    errorBox.textContent = message;
    errorBox.classList.remove("hidden");
}

function hideError() {
    errorBox.classList.add("hidden");
}

document.querySelectorAll(".example-btn").forEach(button => {
    button.addEventListener("click", () => {
        const text = button.textContent.trim();

        const examples = {
            "FastAPI CRUD API": "Create a FastAPI CRUD API for managing books",
            "JWT Authentication": "Create JWT authentication using Flask",
            "Web Scraper": "Create a Python web scraper using BeautifulSoup",
            "Pandas Analysis": "Create a Pandas data analysis script for CSV files"
        };

        promptInput.value = examples[text] || text;
    });
});

promptInput.addEventListener("keydown", event => {
    if (event.ctrlKey && event.key === "Enter") {
        generateCode();
    }
});
