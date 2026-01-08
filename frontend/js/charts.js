let engagementChart = null;

function drawChart(posts) {
  const ctx = document.getElementById("engagementChart");

  if (engagementChart) {
    engagementChart.destroy();
  }

  const labels = posts.map(p => p.platform);
  const data = posts.map(p => p.likes + p.comments + p.shares);

  engagementChart = new Chart(ctx, {
    type: 'bar',
    data: {
      labels,
      datasets: [{
        label: 'Engagement',
        data
      }]
    }
  });
}
