/**
 * @param {number} n
 * @return {number}
 */
var totalMoney = function(n) {
    let dayCounter = 1;
    let weekCounter = 1;
    let dayWeeklyCounter = 1;
    let result = 0;

    while(dayCounter !== n + 1) {
        result += dayWeeklyCounter;
        dayWeeklyCounter++;
        dayCounter++;

        if(dayCounter % 7 === 1) {
            weekCounter++;
            dayWeeklyCounter = weekCounter;
        }
    }

    return result;
};