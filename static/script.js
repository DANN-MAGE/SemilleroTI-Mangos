document.addEventListener("DOMContentLoaded", () => {
    // Buttons
    const btnCamera = document.getElementById("btn-camera");
    const btnUploadVideo = document.getElementById("btn-upload-video");
    const btnUploadImage = document.getElementById("btn-upload-image");
    
    // Hidden inputs
    const inputVideo = document.getElementById("input-video");
    const inputImage = document.getElementById("input-image");
    
    // View
    const videoStream = document.getElementById("video-stream");
    const placeholder = document.getElementById("placeholder");
    const videoControls = document.getElementById("video-controls");
    
    // Stats
    const countSano = document.getElementById("count-sano");
    const countEnfermo = document.getElementById("count-enfermo");
    
    let statsInterval = null;
    let isDetecting = false;
    let currentInputType = null;

    // History Pagination Variables
    let currentHistoryPage = 1;
    const historyItemsPerPage = 10;
    let allHistoryData = [];

    // History
    loadHistory();

    document.getElementById("btn-refresh-history").addEventListener("click", () => {
        currentHistoryPage = 1;
        loadHistory();
    });
    document.getElementById("btn-delete-last").addEventListener("click", async () => {
        if (confirm("¿Estás seguro de eliminar el último registro?")) {
            try {
                const res = await fetch("/api/history/last", { method: "DELETE" });
                if (res.ok) loadHistory();
            } catch (e) { console.error(e); }
        }
    });
    document.getElementById("btn-delete-all").addEventListener("click", async () => {
        if (confirm("¿Estás seguro de limpiar todo el historial?")) {
            try {
                const res = await fetch("/api/history/all", { method: "DELETE" });
                if (res.ok) {
                    currentHistoryPage = 1;
                    loadHistory();
                }
            } catch (e) { console.error(e); }
        }
    });

    // Pagination Event Listeners
    document.getElementById("btn-prev-page").addEventListener("click", () => {
        if (currentHistoryPage > 1) {
            currentHistoryPage--;
            renderHistoryPage();
        }
    });

    document.getElementById("btn-next-page").addEventListener("click", () => {
        const totalPages = Math.ceil(allHistoryData.length / historyItemsPerPage) || 1;
        if (currentHistoryPage < totalPages) {
            currentHistoryPage++;
            renderHistoryPage();
        }
    });

    // Handle Active States for Source Buttons
    function setActiveButton(button) {
        [btnCamera, btnUploadVideo, btnUploadImage].forEach(b => b.classList.remove("source-btn--active"));
        if(button) button.classList.add("source-btn--active");
    }

    // Camera
    btnCamera.addEventListener("click", async () => {
        if (isDetecting) await fetch("/api/inference/stop", { method: "POST" });
        setActiveButton(btnCamera);
        try {
            const res = await fetch("/api/inference/start_camera", { method: "POST" });
            if (res.ok) {
                currentInputType = "camera";
                startStream();
            }
        } catch (e) { console.error(e); }
    });

    // Video Upload
    btnUploadVideo.addEventListener("click", () => inputVideo.click());
    inputVideo.addEventListener("change", async (e) => {
        const file = e.target.files[0];
        if (!file) return;
        
        if (isDetecting) await fetch("/api/inference/stop", { method: "POST" });
        setActiveButton(btnUploadVideo);
        const formData = new FormData();
        formData.append("file", file);
        
        try {
            placeholder.textContent = "Cargando video...";
            const res = await fetch("/api/inference/start_video", { method: "POST", body: formData });
            if (res.ok) {
                currentInputType = "video";
                startStream();
            }
        } catch (e) { console.error(e); }
    });

    // Image Upload
    btnUploadImage.addEventListener("click", () => inputImage.click());
    inputImage.addEventListener("change", async (e) => {
        const file = e.target.files[0];
        if (!file) return;
        
        setActiveButton(btnUploadImage);
        stopStream();
        currentInputType = "image";
        
        const formData = new FormData();
        formData.append("file", file);
        
        try {
            placeholder.textContent = "Procesando imagen...";
            placeholder.style.display = "block";
            videoStream.style.display = "none";
            videoControls.style.display = "none";
            
            const res = await fetch("/api/inference/process_image", { method: "POST", body: formData });
            
            if (res.ok) {
                const data = await res.json();
                placeholder.style.display = "none";
                videoStream.src = "data:image/jpeg;base64," + data.image;
                videoStream.style.height = "100%";
                videoStream.style.display = "block";
                
                updateStatsUI(data.stats.sanos, data.stats.enfermos);
                loadHistory();
            }
        } catch (e) { console.error(e); }
    });

    function startStream() {
        videoStream.src = `/api/inference/stream?t=${new Date().getTime()}`;
        videoStream.style.display = "block";
        placeholder.style.display = "none";
        
        if (currentInputType === "video") {
            videoControls.style.display = "flex";
            videoStream.style.height = "calc(100% - 40px)";
        } else {
            videoControls.style.display = "none";
            videoStream.style.height = "100%";
        }
        
        isDetecting = true;
        
        if (statsInterval) clearInterval(statsInterval);
        statsInterval = setInterval(fetchStats, 1000);
    }

    function stopStream() {
        videoStream.src = "";
        videoStream.style.display = "none";
        videoControls.style.display = "none";
        
        placeholder.style.display = "block";
        placeholder.textContent = "Selecciona una fuente de entrada para iniciar...";
        
        isDetecting = false;
        setActiveButton(null);
        currentInputType = null;
        
        if (statsInterval) {
            clearInterval(statsInterval);
            statsInterval = null;
        }
        
        updateStatsUI(0, 0);
    }

    async function fetchStats() {
        try {
            const res = await fetch("/api/inference/stats");
            if (res.ok) {
                const data = await res.json();
                updateStatsUI(data.sanos, data.enfermos);
            }
        } catch (e) { console.error(e); }
    }

    function updateStatsUI(sanos, enfermos) {
        countSano.textContent = sanos;
        countEnfermo.textContent = enfermos;
    }

    async function loadHistory() {
        try {
            const res = await fetch("/api/history/");
            if (res.ok) {
                const data = await res.json();
                allHistoryData = data.sessions;
                renderHistoryPage();
            }
        } catch (e) { console.error(e); }
    }

    function renderHistoryPage() {
        const tbody = document.getElementById("history-body");
        tbody.innerHTML = "";
        
        const totalPages = Math.ceil(allHistoryData.length / historyItemsPerPage) || 1;
        if (currentHistoryPage > totalPages) currentHistoryPage = totalPages;
        if (currentHistoryPage < 1) currentHistoryPage = 1;
        
        const startIndex = (currentHistoryPage - 1) * historyItemsPerPage;
        const endIndex = startIndex + historyItemsPerPage;
        const pageData = allHistoryData.slice(startIndex, endIndex);
        
        pageData.forEach(session => {
            const tr = document.createElement("tr");
            if (session.mangos_enfermos > 0) tr.style.backgroundColor = "rgba(192, 57, 43, 0.04)";
            else if (session.mangos_sanos > 0) tr.style.backgroundColor = "rgba(58, 125, 46, 0.04)";

            const date = new Date(session.fecha_hora).toLocaleString('es-CO');
            
            tr.innerHTML = `
                <td>${date}</td>
                <td style="text-transform: capitalize;">${session.tipo_entrada}</td>
                <td>${session.total_mangos_detectados}</td>
                <td style="color:var(--color-healthy); font-weight:bold;">${session.mangos_sanos}</td>
                <td style="color:var(--color-diseased); font-weight:bold;">${session.mangos_enfermos}</td>
            `;
            tbody.appendChild(tr);
        });

        // Update Pagination Controls
        document.getElementById("page-info").textContent = `Pág ${currentHistoryPage}/${totalPages}`;
        document.getElementById("btn-prev-page").disabled = currentHistoryPage === 1;
        document.getElementById("btn-next-page").disabled = currentHistoryPage === totalPages;
    }
});
