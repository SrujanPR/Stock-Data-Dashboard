const form = document.getElementById("stock-form");
const notice = document.getElementById("notice");
const cards = document.getElementById("cards");

form.addEventListener("submit", async (e) => {
  e.preventDefault();

  notice.textContent = "Fetching historical data...";
  cards.innerHTML = "";

  const symbolInput = e.target.symbol.value;
  const symbols = symbolInput.split(",").map(s => s.trim().toUpperCase()).filter(Boolean);

  // Trigger backend fetch only once
  const resp = await fetch("/fetch", {
    method: "POST",
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
    body: `symbol=${encodeURIComponent(symbolInput)}`
  });
  const meta = await resp.json();

  if (!resp.ok) {
    notice.textContent = `Error: ${meta.error || "Unknown error"}`;
    return;
  }

  notice.textContent = `Inserted ${meta.rows_inserted} rows. Rendering charts...`;

  // Now fetch per-symbol data AFTER DB insert is complete
  for (const sym of symbols) {
    const [stats, history] = await Promise.all([
      fetch(`/stats/${sym}`).then(r => r.json()),
      fetch(`/history/${sym}`).then(r => r.json())
    ]);

    // If no data, skip
    if (!history.length || stats.error) {
      const warn = document.createElement("div");
      warn.className = "card";
      warn.innerHTML = `<h3>${sym}</h3><p>No data found.</p>`;
      cards.appendChild(warn);
      continue;
    }

    // Create unique card + canvas
    const card = document.createElement("div");
    card.className = "card";
    const canvasId = `chart-${sym}-${Math.random().toString(36).substring(2, 8)}`;

    const trendClass = stats.trend === "Up" ? "up" :
                       stats.trend === "Down" ? "down" : "flat";

    card.innerHTML = `
      <h3>${sym}</h3>
      <div class="stat">
        <span>Latest: <strong>${stats.latest}</strong></span>
        <span>Avg: <strong>${stats.average}</strong></span>
        <span>Min: <strong>${stats.min}</strong></span>
        <span>Max: <strong>${stats.max}</strong></span>
        <span class="badge ${trendClass}">
            ${stats.trend} • ${stats.percent_change}%
        </span>
      </div>
      <canvas id="${canvasId}"></canvas>
    `;

    cards.appendChild(card);

    // Prepare chart data
    const labels = history.map(row => row.date);
    const prices = history.map(row => row.price);

    const ctx = document.getElementById(canvasId).getContext("2d");
    new Chart(ctx, {
      type: "line",
      data: {
        labels,
        datasets: [{
          label: `${sym} Close`,
          data: prices,
          borderWidth: 2,
          pointRadius: 0,
          fill: false,
        }]
      },
      options: {
        maintainAspectRatio: false,
        responsive: true,
        scales: {
          x: { ticks: { autoSkip: true, maxTicksLimit: 8 } },
          y: { beginAtZero: false }
        }
      }
    });
  }

  notice.textContent = "Done.";
});
