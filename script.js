const fileInput = document.getElementById("fileInput");
const totalCount = document.getElementById("totalCount");
const errorCount = document.getElementById("errorCount");
const warningCount = document.getElementById("warningCount");
const otherCount = document.getElementById("otherCount");
const tableBody = document.getElementById("logTableBody");
const resultCount = document.getElementById("resultCount");
const searchInput = document.getElementById("searchInput");
const severityFilter = document.getElementById("severityFilter");
const emptyState = document.getElementById("emptyState");

let records = [];

function getValue(record, keys) {
    for (const key of keys) {
        if (record[key] !== undefined && record[key] !== null) {
            return record[key];
        }
    }
    return "";
}

function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, char => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#39;"
    })[char]);
}

function displayRecords() {
    const search = searchInput.value.toLowerCase();
    const severity = severityFilter.value;

    const filtered = records.filter(record => {
        const text = JSON.stringify(record).toLowerCase();
        const recordSeverity = String(record.severity || "OTHER").toUpperCase();

        return text.includes(search) &&
            (severity === "ALL" || recordSeverity === severity);
    });

    tableBody.innerHTML = filtered.map(record => {
        const level = String(record.severity || "OTHER").toUpperCase();
        const source = getValue(record, ["source_file", "filename", "file"]);
        const line = getValue(record, ["line", "line_number", "line_no"]);
        const message = getValue(record, ["message", "description", "text"]);
        const explanation = getValue(record, ["explanation", "details"]);
        const guidance = getValue(record, ["guidance", "recommendation", "action"]);

        return `
            <tr>
                <td>${escapeHTML(level)}</td>
                <td>${escapeHTML(source)}</td>
                <td>${escapeHTML(line)}</td>
                <td>${escapeHTML(message || explanation)}</td>
                <td>${escapeHTML(guidance)}</td>
            </tr>
        `;
    }).join("");

    resultCount.textContent =
        `Showing ${filtered.length} of ${records.length} entries`;

    emptyState.hidden = filtered.length !== 0;
}

fileInput.addEventListener("change", async function () {
    const file = fileInput.files[0];
    if (!file) return;

    try {
        const data = JSON.parse(await file.text());

        if (!Array.isArray(data)) {
            throw new Error("Expected a JSON list of records.");
        }

        records = data;

        const errors = records.filter(
            r => String(r.severity).toUpperCase() === "ERROR"
        ).length;

        const warnings = records.filter(
            r => String(r.severity).toUpperCase() === "WARNING"
        ).length;

        totalCount.textContent = records.length;
        errorCount.textContent = errors;
        warningCount.textContent = warnings;
        otherCount.textContent = records.length - errors - warnings;

        document.querySelector(".demo-pill").textContent = "REAL DATA";
        document.getElementById("dataNotice").hidden = true;

        displayRecords();
    } catch (error) {
        alert("Could not load JSON: " + error.message);
    }
});

searchInput.addEventListener("input", displayRecords);
severityFilter.addEventListener("change", displayRecords);

document.getElementById("resetBtn").addEventListener("click", () => {
    searchInput.value = "";
    severityFilter.value = "ALL";
    displayRecords();
});

document.getElementById("dismissNotice").addEventListener("click", () => {
    document.getElementById("dataNotice").hidden = true;
});

document.getElementById("printBtn").addEventListener("click", () => {
    window.print();
});