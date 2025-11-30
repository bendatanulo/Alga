class Solution(object):
    def totalMoney(self, n):
        """
        :type n: int
        :rtype: int
        """
        dayCounter = 1
        weekCounter = 1
        dayWeeklyCounter = 1
        result = 0

        while dayCounter != n + 1:
            result += dayWeeklyCounter
            dayWeeklyCounter += 1
            dayCounter += 1

            if dayCounter % 7 == 1:
                weekCounter += 1
                dayWeeklyCounter = weekCounter

        return result