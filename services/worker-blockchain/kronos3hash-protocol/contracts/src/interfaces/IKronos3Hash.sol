// SPDX-License-Identifier: UNLICENSED
pragma solidity >=0.8.0 <0.10.0;
interface IKronos3Hash {
    event Registered(bytes32 indexed folioHash, address indexed registrant);
    event Revoked(bytes32 indexed folioHash, address indexed revoker);
    function register(bytes32 folioHash) external;
    function revoke(bytes32 folioHash) external;
    function isRevoked(bytes32 folioHash) external view returns (bool);
}
