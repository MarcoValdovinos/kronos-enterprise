export class WalletRotation {
  private i = 0;
  constructor(private wallets: string[]) {}
  next(): string {
    if (!this.wallets.length) throw new Error("limon: sin wallets");
    const w = this.wallets[this.i % this.wallets.length];
    this.i++;
    return w;
  }
}
