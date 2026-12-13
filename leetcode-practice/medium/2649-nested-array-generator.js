// 2649. Nested Array Generator (Medium)
// https://leetcode.com/problems/nested-array-generator/
// Submission 2211204166 -- Accepted, JavaScript

// My thinking:
// I loop over the items of the array and handle each one in turn. If an item
// is itself an array, I hand it to the same generator with yield*, so its
// values come out in order. If it is a plain value, I yield it directly.
// The recursion keeps the depth-first, left-to-right order, and the generator
// only produces values as the caller asks for them.

/**
 * @param {Array} arr
 * @return {Generator}
 */
var inorderTraversal = function*(arr) {
    for (const item of arr) {
        if (Array.isArray(item)) {
            yield* inorderTraversal(item);
        } else {
            yield item;
        }
    }
};
