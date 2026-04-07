function renderizarGraficos(leituras) {
    if (!leituras || leituras.length === 0) return;

    const labels = leituras.map(l => l.timestamp ? l.timestamp.substring(11, 16) : '').reverse();
    const temps = leituras.map(l => l.temperatura).reverse();
    const umids = leituras.map(l => l.umidade).reverse();

    const ctxTemp = document.getElementById('graficoTemp');
    if (ctxTemp) {
        new Chart(ctxTemp, {
            type: 'line',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Temperatura (°C)',
                    data: temps,
                    borderColor: '#e53935',
                    backgroundColor: 'rgba(229,57,53,0.1)',
                    tension: 0.4,
                    fill: true,
                    pointRadius: 4,
                    pointHoverRadius: 6
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { position: 'top' },
                    title: { display: true, text: 'Variação de Temperatura' }
                },
                scales: {
                    y: { beginAtZero: false, title: { display: true, text: '°C' } },
                    x: { title: { display: true, text: 'Horário' } }
                }
            }
        });
    }

    const ctxUmid = document.getElementById('graficoUmid');
    if (ctxUmid) {
        new Chart(ctxUmid, {
            type: 'line',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Umidade (%)',
                    data: umids,
                    borderColor: '#1a73e8',
                    backgroundColor: 'rgba(26,115,232,0.1)',
                    tension: 0.4,
                    fill: true,
                    pointRadius: 4,
                    pointHoverRadius: 6
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { position: 'top' },
                    title: { display: true, text: 'Variação de Umidade' }
                },
                scales: {
                    y: { beginAtZero: false, min: 0, max: 100, title: { display: true, text: '%' } },
                    x: { title: { display: true, text: 'Horário' } }
                }
            }
        });
    }
}

function carregarEstatisticas() {
    const grid = document.getElementById('stats-grid');
    if (!grid) return;

    fetch('/api/estatisticas')
        .then(r => r.json())
        .then(data => {
            grid.innerHTML = `
                <div class="stat-card">
                    <h3>Temperatura Média</h3>
                    <div class="stat-value">${data.temp_media ? data.temp_media.toFixed(1) : '—'}°C</div>
                    <div class="stat-sub">Mín: ${data.temp_min ? data.temp_min.toFixed(1) : '—'}°C | Máx: ${data.temp_max ? data.temp_max.toFixed(1) : '—'}°C</div>
                </div>
                <div class="stat-card">
                    <h3>Umidade Média</h3>
                    <div class="stat-value">${data.umid_media ? data.umid_media.toFixed(1) : '—'}%</div>
                    <div class="stat-sub">Mín: ${data.umid_min ? data.umid_min.toFixed(1) : '—'}% | Máx: ${data.umid_max ? data.umid_max.toFixed(1) : '—'}%</div>
                </div>
                <div class="stat-card">
                    <h3>Pressão Média</h3>
                    <div class="stat-value">${data.press_media ? data.press_media.toFixed(1) : '—'} hPa</div>
                    <div class="stat-sub">Mín: ${data.press_min ? data.press_min.toFixed(1) : '—'} | Máx: ${data.press_max ? data.press_max.toFixed(1) : '—'}</div>
                </div>
                <div class="stat-card">
                    <h3>Total de Leituras</h3>
                    <div class="stat-value">${data.total || 0}</div>
                    <div class="stat-sub">No banco de dados</div>
                </div>
            `;
        })
        .catch(() => {
            if (grid) grid.innerHTML = '<div class="stat-card loading">Erro ao carregar estatísticas.</div>';
        });
}

function iniciarAutoAtualizacao(ultimoId, intervaloMs = 5000) {
    let lastSeenId = Number(ultimoId || 0);

    setInterval(() => {
        fetch('/leituras?formato=json&pagina=1&por_pagina=1', { cache: 'no-store' })
            .then(r => r.ok ? r.json() : null)
            .then(payload => {
                if (!payload || !payload.leituras || payload.leituras.length === 0) return;
                const newest = payload.leituras[0];
                const newestId = Number(newest.id || 0);
                if (newestId > lastSeenId) {
                    location.reload();
                }
            })
            .catch(() => {});
    }, intervaloMs);
}

window.iniciarAutoAtualizacao = iniciarAutoAtualizacao;
