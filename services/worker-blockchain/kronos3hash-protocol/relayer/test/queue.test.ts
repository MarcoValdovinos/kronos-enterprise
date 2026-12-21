import { RevocationQueue } from "../src/queue/revocationQueue";
const q = new RevocationQueue();
q.push("0x" + "1".repeat(64), 1);
q.push("0x" + "2".repeat(64), 10);
if (q.shift()?.priority !== 10) throw new Error("priority failed");
console.log("OK queue.test");
