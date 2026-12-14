
const generateBtn = document.getElementById("generateBtn");

generateBtn.addEventListener("click", async function () {

    const input = document.getElementById("qrInput").value;

    if (!input.trim()) {
        alert("Please enter URL or Text");
        return;
    }

    try {
        const response = await fetch("/generate", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                data: input
            })
        });

        const result = await response.json();

        if (!response.ok) {
            alert(result.error);
            return;
        }

        document.getElementById("qrResult").innerHTML = `
            <h3>QR Generated Successfully!</h3>
            <img src="${result.image_url}" width="200">
            <br>
            <a href="${result.image_url}" download>
                Download QR
            </a>
        `;

    } catch (error) {
        console.error(error);
        alert("Something went wrong!");
    }

});
