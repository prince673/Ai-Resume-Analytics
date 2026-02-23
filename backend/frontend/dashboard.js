document.addEventListener('DOMContentLoaded', () => {
    const dataString = localStorage.getItem('resumeData');

    if (!dataString) {
        alert("No analysis data found. Redirecting to upload.");
        window.location.href = 'index.html';
        return;
    }

    const data = JSON.parse(dataString);
    renderDashboard(data);
});

function renderDashboard(data) {
    // Profile
    setText('p-name', data.profile.name || 'Not detected');
    setText('p-email', data.profile.email || 'Not detected');
    setText('p-phone', data.profile.phone || 'Not detected');
    setText('p-location', data.profile.location || 'Not detected');

    // Scores
    setText('ats-score', Math.round(data.scores.ats_score));
    setText('skill-score', Math.round(data.scores.skill_score));
    setText('layout-score', Math.round(data.scores.layout_score));

    // Skills
    const skillContainer = document.getElementById('skills-list');
    skillContainer.innerHTML = '';
    data.skills.forEach(skill => {
        const tag = document.createElement('span');
        tag.className = 'tag';
        tag.textContent = skill;
        skillContainer.appendChild(tag);
    });

    // Suggestions
    renderList('suggestions-list', data.suggestions);

    // Layout
    renderList('layout-list', data.layout_analysis);

    // Export Event
    document.getElementById('export-btn').addEventListener('click', async () => {
        try {
            const response = await fetch('http://localhost:8000/api/resumes/export/csv');
            if (!response.ok) throw new Error("Export failed");

            const blob = await response.blob();
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = "resumes_report.csv";
            document.body.appendChild(a);
            a.click();
            a.remove();
        } catch (err) {
            alert("Failed to export report: " + err.message);
        }
    });
}

function setText(id, value) {
    document.getElementById(id).textContent = value;
}

function renderList(elementId, items) {
    const list = document.getElementById(elementId);
    list.innerHTML = '';
    items.forEach(item => {
        const li = document.createElement('li');
        li.textContent = item;
        list.appendChild(li);
    });
}
