class Solution:
    def dayOfTheWeek(self, day: int, month: int, year: int) -> str:

        week = [
            "Sunday",
            "Monday",
            "Tuesday",
            "Wednesday",
            "Thursday",
            "Friday",
            "Saturday",
        ]
        days = 0
        # Month codes
        months = [3, 0, 3, 2, 3, 2, 3, 3, 2, 3, 2, 3]

        months[1] = 1 if (year % 4 == 0) and (year % 100 != 0 or year % 400 == 0) else 0
        year -= 1
        years = {1: 5, 2: 3, 3: 1, 0: 0}
        days += years[(year % 400)//100]
        ly = (year % 100) // 4
        oy = (year % 100) - ly
        days += ly * 2 + oy

        for i in range(month - 1):
            days += months[i]

        days += day % 7

        return week[days % 7]
        # import datetime

        # date = datetime.date(year, month, day)

        # days = ["Monday", "Tuesday", "Wednesday",
        #         "Thursday", "Friday", "Saturday", "Sunday"]

        # return days[date.weekday()]