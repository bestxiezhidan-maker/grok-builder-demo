// Grok API integration demo
async function askGrok(prompt) {
  const res = await fetch("https://api.x.ai/v1/chat/completions", {
    method: "POST",
    headers: { "Content-Type": "application/json", Authorization: `Bearer ${process.env.XAI_API_KEY}` },
    body: JSON.stringify({ model: "grok-4", messages: [{ role: "user", content: prompt }] })
  });
  return res.json();
}
module.exports = { askGrok };
