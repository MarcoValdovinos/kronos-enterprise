// SPDX-License-Identifier: UNLICENSED
pragma solidity >=0.8.0 <0.10.0;
import {Kronos3HashRegistry} from "../../src/core/Kronos3HashRegistry.sol";
// limon: integracion real con relayer no verificada. Solo flujo on-chain.
contract RelayerIntegrationTest {
    function testRelayerFlowOnChain() public {
        Kronos3HashRegistry r = new Kronos3HashRegistry();
        bytes32 h = keccak256("relayer-folio");
        r.register(h);
        r.revoke(h);
        require(r.isRevoked(h), "not revoked");
    }
}
