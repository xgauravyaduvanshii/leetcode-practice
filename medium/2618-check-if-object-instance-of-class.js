// 2618. Check if Object Instance of Class (Medium)
// https://leetcode.com/problems/check-if-object-instance-of-class/
// Submission 2211202924 -- Accepted, JavaScript

// My thinking:
// I check whether the object is null or undefined first, since those have no
// prototype chain and would throw if I tried to walk it. Then I walk up the
// object's prototype chain one link at a time with Object.getPrototypeOf,
// comparing each link against the class function's prototype. If I find a
// match, the object is an instance; if I reach the end of the chain without
// one, it is not. This also works for primitives, because getPrototypeOf
// gives me their wrapper prototype, and for classes, since a class's
// prototype sits in the chain of its instances.

/**
 * @param {*} obj
 * @param {*} classFunction
 * @return {boolean}
 */
var checkIfInstanceOf = function(obj, classFunction) {
    if (obj === null || obj === undefined) return false;
    if (typeof classFunction !== 'function') return false;
    let proto = Object.getPrototypeOf(obj);
    while (proto !== null) {
        if (proto === classFunction.prototype) return true;
        proto = Object.getPrototypeOf(proto);
    }
    return false;
};
