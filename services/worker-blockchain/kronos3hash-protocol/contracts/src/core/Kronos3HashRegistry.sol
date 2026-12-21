// SPDX-License-Identifier: UNLICENSED
pragma solidity >=0.8.0 <0.10.0;
import {IKronos3Hash} from "../interfaces/IKronos3Hash.sol";
// limon: UUPS no implementado en este esqueleto.
contract Kronos3HashRegistry is IKronos3Hash {
    mapping(bytes32 => bool) public registered;
    mapping(bytes32 => bool) public revoked;
    function register(bytes32 folioHash) external {
        require(folioHash != bytes32(0), "zero hash");
        require(!registered[folioHash], "exists");
        registered[folioHash] = true;
        emit Registered(folioHash, msg.sender);
    }
    function revoke(bytes32 folioHash) external {
        require(registered[folioHash], "not found");
        revoked[folioHash] = true;
        emit Revoked(folioHash, msg.sender);
    }
    function isRevoked(bytes32 folioHash) external view returns (bool) {
        return revoked[folioHash];
    }
}
