var rob = function(nums) {
    const hossz = nums.length;
    if (hossz === 1) return nums[0];
    if (hossz === 2) return Math.max(nums[0], nums[1]);
 
    let elozo = nums[0];
    let akt = Math.max(nums[0], nums[1]);
 
    for (let i = 2; i < hossz; i++) {
        const slave = akt;
        akt = Math.max(nums[i] + elozo, akt);
        elozo = slave;
    }
 
    return akt;
};