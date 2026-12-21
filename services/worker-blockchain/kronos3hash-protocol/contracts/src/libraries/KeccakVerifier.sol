// SPDX-License-Identifier: UNLICENSED
pragma solidity >=0.8.0 <0.10.0;
library KeccakVerifier {
    function hashFolio(bytes memory data) internal pure returns (bytes32) {
        return keccak256(data);
    }
}
