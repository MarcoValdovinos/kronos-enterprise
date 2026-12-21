// SPDX-License-Identifier: UNLICENSED
pragma solidity >=0.8.0 <0.10.0;
import {KeccakVerifier} from "../src/libraries/KeccakVerifier.sol";
contract KeccakVerifierTest {
    function testHashFolio() public pure {
        require(KeccakVerifier.hashFolio("abc") == keccak256("abc"), "hash mismatch");
        require(KeccakVerifier.hashFolio("abc") != KeccakVerifier.hashFolio("abd"), "collision in test");
    }
}
