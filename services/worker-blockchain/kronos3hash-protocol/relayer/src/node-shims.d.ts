declare module "http" {
  export function createServer(handler: (req: any, res: any) => void): any;
}
