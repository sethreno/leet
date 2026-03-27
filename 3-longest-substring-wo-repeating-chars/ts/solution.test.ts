import assert from "node:assert/strict";
import { lengthOfLongestSubstring } from "./solution";

assert.equal(lengthOfLongestSubstring("abcabcbb"), 3);
assert.equal(lengthOfLongestSubstring("bbbbb"), 1);
assert.equal(lengthOfLongestSubstring("pwwkew"), 3);
assert.equal(lengthOfLongestSubstring(""), 0);

console.log("All tests passed.");
