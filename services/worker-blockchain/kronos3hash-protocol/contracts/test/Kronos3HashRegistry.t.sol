// SPDX-License-Identifier: UNLICENSED
pragma solidity >=0.8.0 <0.10.0;
import {Kronos3HashRegistry} from "../src/core/Kronos3HashRegistry.sol";
contract Kronos3HashRegistryTest {
    Kronos3HashRegistry internal r;
    function setUp() public { r = new Kronos3HashRegistry(); }
    function testRegisterAndRevoke() public {
        bytes32 h = keccak256("folio-1");
        r.register(h);
        require(r.registered(h), "not registered");
        require(!r.isRevoked(h), "revoked early");
        r.revoke(h);
        require(r.isRevoked(h), "not revoked");
    }
    function testRegisterZeroReverts() public {
        try r.register(bytes32(0)) { revert("should revert"); } catch {}
    }
}
