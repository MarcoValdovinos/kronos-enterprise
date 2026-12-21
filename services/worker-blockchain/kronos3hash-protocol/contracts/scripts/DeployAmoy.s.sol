// SPDX-License-Identifier: UNLICENSED
pragma solidity >=0.8.0 <0.10.0;
import {Kronos3HashRegistry} from "../src/core/Kronos3HashRegistry.sol";
// limon: requiere forge-std Script y RPC Amoy verificados para desplegar.
contract DeployAmoy {
    function deploy() external returns (Kronos3HashRegistry) {
        return new Kronos3HashRegistry();
    }
}
