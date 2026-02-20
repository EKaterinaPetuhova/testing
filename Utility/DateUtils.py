from datetime import datetime


class DateUtils:

    @staticmethod
    def get_nearest_date(date):

        month = datetime.strptime(date + " 2024", "%B %d %Y").month
        day = datetime.strptime(date + " 2024", "%B %d %Y").day
        year = datetime.now().year

        if month == 2 and day == 29 and year % 4 == 0:
            return datetime(year, month, day)
        elif month == 2 and day == 29:
            dates = [
                datetime(year - year % 4, month, day),
                datetime(year + (4 - year % 4), month, day),
            ]
        else:
            dates = [
                datetime(year - 1, month, day),
                datetime(year, month, day),
                datetime(year + 1, month, day)
            ]
        return min(dates, key=lambda d: abs((d - datetime.now()).days))

    @staticmethod
    def format_date(date, width, separator):
        return f"{str(date.month).zfill(width)}{separator}{str(date.day).zfill(width)}{separator}{date.year}"

    @staticmethod
    def format_date_time(date):
        return date.strftime("%B %d, %Y %I:%M %p").replace(" 0", " ")
