import { RevocationQueue } from "../queue/revocationQueue";
export function revoke(queue: RevocationQueue, folioHash: unknown, priority = 0) {
  if (typeof folioHash !== "string" || !/^0x[0-9a-fA-F]{64}$/.test(folioHash)) {
    return { ok: false, error: "folioHash invalido: se espera 0x + 64 hex" };
  }
  queue.push(folioHash, priority);
  return { ok: true, queued: queue.size() };
}
