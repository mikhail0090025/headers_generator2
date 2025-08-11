document.getElementById("generate_button").addEventListener("click", function() {
    const inputText = document.getElementById("input_text").value;
    const resultDiv = document.getElementById("result");
    const errorMessage = document.getElementById("error_message");

    fetch("http://127.0.0.1:5000/get_header/", {  // Измени порт на 8000 или 5000
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ text: inputText })
    })
    .then(response => {
        if (!response.ok) {
            throw new Error(`Network response was not ok: ${response.status}`);
        }
        return response.json();
    })
    .then(data => {
        console.log("Response data:", data);
        resultDiv.style.display = "block";
        document.getElementById("header_output").innerText = data;  // Измени header на title
        errorMessage.innerText = "";
    })
    .catch(error => {
        console.error("There was a problem with the fetch operation:", error);
        errorMessage.innerText = "Error generating header: " + error.message;
        resultDiv.style.display = "none";
    });
});

document.getElementById("result").style.display = "none";