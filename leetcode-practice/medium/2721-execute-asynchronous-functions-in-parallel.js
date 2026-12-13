// 2721. Execute Asynchronous Functions in Parallel (Medium)
// https://leetcode.com/problems/execute-asynchronous-functions-in-parallel/
// Submission 2205542557 -- Accepted, JavaScript
// My thinking: I start every function at once and keep
// each answer in its own slot, so the results come back
// in the same order the functions were given. A counter
// tracks how many have finished; when the last one lands
// I resolve with the full array, and the first rejection
// ends it at once. I build the waiting logic by hand —
// the judge forbids the built-in helper on this problem.
var promiseAll = function(functions) {
    return new Promise((resolve, reject) => {
        const results = new Array(functions.length);
        let done = 0;
        if (functions.length === 0) {
            resolve(results);
            return;
        }
        functions.forEach((fn, i) => {
            try {
                fn().then((value) => {
                    results[i] = value;
                    done += 1;
                    if (done === functions.length) {
                        resolve(results);
                    }
                }, reject);
            } catch (err) {
                reject(err);
            }
        });
    });
};
