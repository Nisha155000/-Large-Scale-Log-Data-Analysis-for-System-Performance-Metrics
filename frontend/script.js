function upload() {
    const file = document.getElementById('fileInput').files[0];
    const formData = new FormData();
    formData.append("file", file);

    fetch("http://127.0.0.1:5000/upload", {
        method: "POST",
        body: formData
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("latency").innerText = data.avg_latency;
        document.getElementById("error").innerText = data.error_rate;
        document.getElementById("cpu").innerText = data.peak_cpu;
        document.getElementById("memory").innerText = data.peak_memory;

        let alertDiv = document.getElementById("alerts");
        alertDiv.innerHTML = "";
        data.alerts.forEach(a => {
            alertDiv.innerHTML += `<div class="alert">${a}</div>`;
        });

        new Chart(document.getElementById('serverChart'), {
            type: 'bar',
            data: {
                labels: Object.keys(data.requests_per_server),
                datasets: [{
                    label: 'Requests per Server',
                    data: Object.values(data.requests_per_server)
                }]
            }
        });
    });
}
