import { createServer } from "http";
import { config } from "./config";
import { health } from "./routes/health";
import { revoke } from "./routes/revoke";
import { RevocationQueue } from "./queue/revocationQueue";
import { RateLimiter } from "./limiter/rateLimiter";

const queue = new RevocationQueue();
const limiter = new RateLimiter(60, 60000);

function send(res: any, code: number, body: unknown): void {
  res.writeHead(code, { "content-type": "application/json" });
  res.end(JSON.stringify(body));
}

const server = createServer((req: any, res: any) => {
  const key = req.headers["x-api-key"] || req.socket.remoteAddress || "anon";
  if (!limiter.allow(String(key))) return send(res, 429, { ok: false, error: "rate limit" });

  if (req.method === "GET" && req.url === "/health") {
    return send(res, 200, health());
  }

  if (req.method === "POST" && req.url === "/revoke") {
    let raw = "";
    req.on("data", (chunk: any) => { raw += chunk; });
    req.on("end", () => {
      try {
        const body = JSON.parse(raw || "{}");
        const result = revoke(queue, body.folioHash, body.priority || 0);
        return send(res, result.ok ? 202 : 400, result);
      } catch {
        return send(res, 400, { ok: false, error: "JSON invalido" });
      }
    });
    return;
  }

  return send(res, 404, { ok: false, error: "not found" });
});

server.listen(config.port, () => {
  console.log("kronos3hash-relayer listening on " + config.port);
});
