const BASE = "https://fake-news-detection-ypx8.onrender.com";

export async function predictNews(text) {
  const res = await fetch(`${BASE}/api/predict`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ text }),
  });

  const data = await res.json();

  if (!res.ok) {
    throw new Error(data.error || "Prediction failed.");
  }

  return data;
}
