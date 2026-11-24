/**
 * @param {Function} fn
 * @return {Object}
 */
Array.prototype.groupBy = function (fn) {
    let res = {};
    this.forEach((elem) => {
        if (Object.hasOwn(res, fn(elem))) {
            res[fn(elem)].push(elem);
        } else {
            res[fn(elem)] = [elem];
        }
    })
    return res
};

/**
 * [1,2,3].groupBy(String) // {"1":[1],"2":[2],"3":[3]}
 */