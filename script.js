document.getElementById("uploadForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const fileInput = document.getElementById("resumeFile");
    const formData = new FormData();
    formData.append("resume", fileInput.files[0]);

    const resultDiv = document.getElementById("result");
    resultDiv.style.display = "block";
    resultDiv.innerHTML = "<p>Analyzing... Please wait ⏳</p>";

    const response = await fetch("/analyze", {
        method: "POST",
        body: formData
    });

    const data = await response.json();

    if (data.error) {
        resultDiv.innerHTML = `<p style='color:red;'>${data.error}</p>`;
    } else {
        resultDiv.innerHTML = `
            <h3>✅ Analysis Result</h3>
            <p><strong>Skill Coverage:</strong> ${data.coverage}%</p>
            <p><strong>AI Summary:</strong> ${data.summary}</p>
            <p><strong>Matched Skills:</strong> ${data.found.join(", ")}</p>
            <p><strong>Missing Skills:</strong> ${data.missing.join(", ")}</p>
        `;
    }
});
