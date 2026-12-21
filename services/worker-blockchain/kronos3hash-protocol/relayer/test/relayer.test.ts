import { health } from "../src/routes/health";
import { revoke } from "../src/routes/revoke";
import { RevocationQueue } from "../src/queue/revocationQueue";
if (health().status !== "ok") throw new Error("health failed");
const q = new RevocationQueue();
if (!revoke(q, "0x" + "a".repeat(64)).ok) throw new Error("revoke failed");
if (revoke(q, "mal").ok) throw new Error("validation failed");
console.log("OK relayer.test");
