export type RevocationJob = { folioHash: string; priority: number; createdAt: number };
// Cola en memoria. limon: BullMQ/Redis no verificados.
export class RevocationQueue {
  private jobs: RevocationJob[] = [];
  push(folioHash: string, priority = 0): void {
    this.jobs.push({ folioHash, priority, createdAt: Date.now() });
    this.jobs.sort((a, b) => b.priority - a.priority || a.createdAt - b.createdAt);
  }
  shift(): RevocationJob | undefined { return this.jobs.shift(); }
  size(): number { return this.jobs.length; }
}
