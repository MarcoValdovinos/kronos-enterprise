import { HexHash, RevokeResponse } from "./types";
declare const fetch: any;
export class Kronos3HashClient {
  constructor(private baseUrl: string) {}
  async health(): Promise<unknown> {
    const r = await fetch(this.baseUrl + "/health");
    return r.json();
  }
  async revoke(folioHash: HexHash): Promise<RevokeResponse> {
    const r = await fetch(this.baseUrl + "/revoke", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ folioHash }),
    });
    return r.json();
  }
}
