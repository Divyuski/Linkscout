
document.getElementById("checkBtn").addEventListener("click", async function () {
    const url = document.getElementById("urlInput").value.trim();
    const result = document.getElementById("result");

    if (!url) {
        result.textContent = "Please enter a URL.";
        return;
    }

    result.textContent = "Analysing URL...";

    try {
        const response = await fetch("http://127.0.0.1:8000/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ url: url })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Analysis failed");
        }

        result.textContent = "Prediction: " + data.prediction;

    } catch (error) {
        result.textContent = "Could not connect to Linkscout server.";
    }
});
