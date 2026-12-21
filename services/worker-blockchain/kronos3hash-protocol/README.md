# Kronos3Hash Protocol

Protocolo de registro, verificacion y revocacion de folios mediante hash.

## Arquitectura
- contracts/ Smart contracts Solidity, Foundry/Hardhat
- relayer/ Backend Node.js/TypeScript
- sdk/ts/ SDK TypeScript
- sdk/py/ SDK Python
- docs/ Whitepaper, IP y arquitectura

## Requisitos
- Node.js 20+
- Foundry
- Redis

## Instalacion
    git clone <repo>
    cd kronos3hash-protocol
    cp .env.example .env

## Contratos
    cd contracts
    forge build
    forge test -vvv

## Relayer
    cd relayer
    npm install
    npm run dev

## Licencia
Propietaria Enterprise. Ver LICENSE.

## Gobernanza
51% Humano / 49% IA | Gobernanza algoritmica, propuesta, no coautoria
