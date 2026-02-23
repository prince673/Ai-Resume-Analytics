const uploadArea = document.getElementById('upload-area');
const fileInput = document.getElementById('resume-input');
const loadingDiv = document.getElementById('loading');
const errorDiv = document.getElementById('error-message');

// Drag & Drop
uploadArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    uploadArea.classList.add('dragover');
});

uploadArea.addEventListener('dragleave', () => {
    uploadArea.classList.remove('dragover');
});

uploadArea.addEventListener('drop', (e) => {
    e.preventDefault();
    uploadArea.classList.remove('dragover');
    const files = e.dataTransfer.files;
    if (files.length > 0) handleFiles(files[0]);
});

uploadArea.addEventListener('click', () => fileInput.click());

fileInput.addEventListener('change', () => {
    if (fileInput.files.length > 0) handleFiles(fileInput.files[0]);
});

async function handleFiles(file) {
    if (file.size > 10 * 1024 * 1024) {
        showError("File too large (Max 10MB)");
        return;
    }

    const formData = new FormData();
    formData.append('file', file);

    showLoading(true);
    errorDiv.classList.add('hidden');

    try {
        const response = await fetch('http://localhost:8000/api/resumes/upload', {
            method: 'POST',
            body: formData
        });

        if (!response.ok) {
            const err = await response.json();
            throw new Error(err.detail || 'Upload failed');
        }

        const data = await response.json();

        // Store data in localStorage to pass to dashboard (simple way for MVP)
        localStorage.setItem('resumeData', JSON.stringify(data));
        window.location.href = 'dashboard.html';

    } catch (err) {
        showError(err.message);
    } finally {
        showLoading(false);
    }
}

function showLoading(show) {
    uploadArea.classList.toggle('hidden', show);
    loadingDiv.classList.toggle('hidden', !show);
}

function showError(msg) {
    errorDiv.textContent = msg;
    errorDiv.classList.remove('hidden');
}
