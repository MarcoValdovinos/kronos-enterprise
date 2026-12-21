declare const process: any;
export const config = {
  port: Number(process.env.PORT || 3000),
  rpcUrls: [process.env.RPC_URL, process.env.RPC_URL_FALLBACK].filter(Boolean) as string[],
  redisUrl: process.env.REDIS_URL || "redis://localhost:6379",
};
