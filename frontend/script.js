const textarea = document.getElementById("query");
const resultsDiv = document.getElementById("results");
const endBtn = document.getElementById("endBtn");
const newConvBtn = document.getElementById("newConvBtn");
const conversationContainer = document.getElementById("conversationContainer");

// Function to add a response to the conversation container
function addResponse(title, snippet, link) {
    const responseBox = document.createElement("div");
    responseBox.classList.add("response-box");

    // Check if the response is a video, format it accordingly
    if (link) {
        responseBox.innerHTML = `
            <h3>${title}</h3>
            <a href="${link}" target="_blank" style="color: #007BFF;">${link}</a>
            <p>${snippet}</p>
        `;
    } else {
        responseBox.innerHTML = `
            <h3>${title}</h3>
            <p>${snippet}</p>
        `;
    }

    // Ensure the conversation container exists before appending
    if (conversationContainer) {
        conversationContainer.appendChild(responseBox);
    } else {
        console.error("conversationContainer element not found.");
    }
}

// Handle the search button click
document.getElementById("searchBtn").addEventListener("click", async () => {
    const query = textarea.value.trim();
    if (!query) return;

    resultsDiv.innerHTML = "Searching...";

    try {
        const response = await fetch("http://127.0.0.1:5000/ask", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ query }),
        });

        const data = await response.json();

        if (data.results && data.results.length > 0) {
            data.results.forEach((r, i) => {
                // Format the result properly: show the video links if available
                if (r.link) {
                    addResponse(`${i + 1}. ${r.title}`, r.snippet, r.link);
                } else {
                    addResponse(r.title, r.snippet, null); // For general fitness, no link
                }
            });
        } else {
            resultsDiv.innerHTML = "No results found.";
        }
    } catch (err) {
        resultsDiv.innerHTML = "Error: " + err;
    }
});

// End the conversation and clear the conversation container
endBtn.addEventListener("click", () => {
    conversationContainer.innerHTML = ""; // Clear the conversation
    resultsDiv.innerHTML = ""; // Clear results
    textarea.value = ""; // Clear the input field
});

// Start a new conversation by clearing the conversation container and resetting input
newConvBtn.addEventListener("click", () => {
    conversationContainer.innerHTML = ""; // Clear the conversation
    resultsDiv.innerHTML = ""; // Clear results
    textarea.value = ""; // Reset the input field
});
