export class NonceManager {
  private nonces = new Map<string, number>();
  next(address: string, onChainNonce: number): number {
    const current = Math.max(this.nonces.get(address) ?? onChainNonce, onChainNonce);
    this.nonces.set(address, current + 1);
    return current;
  }
}
