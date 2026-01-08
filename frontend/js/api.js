const BASE_URL = "http://127.0.0.1:8000/api";

async function fetchOverview(platform = "all") {
  const res = await fetch(`${BASE_URL}/analytics/overview?platform=${platform}`);
  if (!res.ok) throw new Error("Failed to fetch overview");
  return res.json();
}

async function fetchPosts() {
  const res = await fetch(`${BASE_URL}/analytics/posts`);
  return res.json();
}

async function queryAI(text) {
  const res = await fetch(`${BASE_URL}/ai/query`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ query: text })
  });
  return res.json();
}

async function fetchOverview(platform = "all") {
  const res = await fetch(`${BASE_URL}/analytics/overview?platform=${platform}`);
  if (!res.ok) throw new Error("Failed to fetch overview");
  return res.json();
}
