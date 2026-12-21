# Gas Benchmarking

Medicion local con Foundry, Solc 0.9.0, 2026-12-20.
No es medicion en Polygon Amoy: Amoy = limon.

## Kronos3HashRegistry
- Deployment Cost: 351862
- Deployment Size: 1418

| Funcion | Min | Avg | Median | Max | Calls |
|---|---:|---:|---:|---:|---:|
| isRevoked | 2810 | 2810 | 2810 | 2810 | 3 |
| register | 21968 | 38042 | 46079 | 46079 | 3 |
| registered | 2806 | 2806 | 2806 | 2806 | 1 |
| revoke | 48028 | 48028 | 48028 | 48028 | 2 |

## Tests
- 4 passed, 0 failed, 0 skipped

## Comando
    cd contracts
    forge test --gas-report
