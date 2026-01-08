async function loadDashboard() {
  const overview = await fetchOverview();

  document.getElementById("totalLikes").innerText = overview.total_likes;
  document.getElementById("totalComments").innerText = overview.total_comments;
  document.getElementById("totalShares").innerText = overview.total_shares;
  document.getElementById("engagementRate").innerText =
    (overview.avg_engagement_rate * 100).toFixed(2) + "%";

  const postsData = await fetchPosts();
  const table = document.getElementById("postsTable");
  table.innerHTML = "";

  postsData.posts.forEach(p => {
    table.innerHTML += `
      <tr>
        <td>${p.platform}</td>
        <td>${p.content_type}</td>
        <td>${p.likes}</td>
        <td>${p.comments}</td>
        <td>${p.shares}</td>
      </tr>`;
  });

  drawChart(postsData.posts);
}

async function askAI() {
  const query = document.getElementById("aiQuery").value;
  const res = await queryAI(query);
  document.getElementById("aiResponse").innerText = res.response;

}

loadDashboard();

document.getElementById("platformSelect").addEventListener("change", async (e) => {
  const platform = e.target.value;
  const overview = await fetchOverview(platform);

  document.getElementById("totalLikes").innerText = overview.total_likes;
  document.getElementById("totalComments").innerText = overview.total_comments;
  document.getElementById("totalShares").innerText = overview.total_shares;
  document.getElementById("engagementRate").innerText =
    (overview.avg_engagement_rate * 100).toFixed(2) + "%";
});
