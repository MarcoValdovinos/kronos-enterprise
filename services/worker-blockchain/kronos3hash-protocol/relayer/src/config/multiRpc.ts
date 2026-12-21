export async function withRpcFallback<T>(urls: string[], fn: (url: string) => Promise<T>): Promise<T> {
  let lastError: unknown;
  for (const url of urls) {
    try { return await fn(url); } catch (e) { lastError = e; }
  }
  throw lastError || new Error("limon: sin RPC configurado");
}
