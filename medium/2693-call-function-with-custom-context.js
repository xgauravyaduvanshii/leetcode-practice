// 2693. Call Function with Custom Context (Medium)
// https://leetcode.com/problems/call-function-with-custom-context/
// Submission 2211205237 -- Accepted, JavaScript

// My thinking:
// To call a function with a chosen this without using the built-in .call, I
// temporarily attach the function to the context object under a fresh Symbol
// key, so it cannot clash with any existing property. Calling it as a method
// of the context makes this point at the context, and I keep the return
// value. Then I delete the temporary property so the context is left exactly
// as I found it, and I return the result.

/**
 * @param {Object} context
 * @param {Array} args
 * @return {null|boolean|number|string|Array|Object}
 */
Function.prototype.callPolyfill = function(context, ...args) {
    const key = Symbol('callPolyfill');
    context[key] = this;
    const result = context[key](...args);
    delete context[key];
    return result;
};
