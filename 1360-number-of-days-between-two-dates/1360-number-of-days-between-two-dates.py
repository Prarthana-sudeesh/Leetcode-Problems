class Solution(object):
    def daysBetweenDates(self, date1, date2):

        def convert(date):
            y = int(date[0:4])
            m = int(date[5:7])
            d = int(date[8:10])

            months = [31, 28, 31, 30, 31, 30,
                      31, 31, 30, 31, 30, 31]

            total = y * 365 + (y-1)//4 - (y-1)//100 + (y-1)//400

            for i in range(m-1):
                total += months[i]

            if m > 2 and (y % 400 == 0 or (y % 4 == 0 and y % 100 != 0)):
                total += 1

            total += d

            return total

        return abs(convert(date1) - convert(date2))

        