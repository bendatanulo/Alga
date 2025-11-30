/**
 * @param {number[]} nums
 * @param {number} k
 * @return {boolean}
 */
var kLengthApart = function(nums, k) {
    distance = true;

    for(let i = 0; i < nums.length; i++) {
        if(nums[i] == 1) {
            if(k == 0) {
                distance = true;
            }
            for(let y = i + 1; y <= i + k; y++) {
                if(nums[y] == 0 || nums[y] == undefined) {
                    distance = true;
                } else {
                    distance = false;
                    return distance;
                }
            }
        }
    }

    return distance;
};