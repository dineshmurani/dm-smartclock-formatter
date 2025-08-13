import os
import time
from datetime import datetime


time_format = int(input("Choose time format (12/24): "))

current_datetime = datetime.now()

if time_format == 12:
    verbose_time = current_datetime.strftime("%A, %B %d, %Y - %H:%M %p")
else:
    verbose_time = current_datetime.strftime("%A, %B %d, %Y - %H:%M")

#print(type(time_format))
#print(time_format)

print(f"Current Local Time(verbose): {verbose_time}")

print(f"Current Local Time(ISO): {current_datetime.strftime("%d %H:%M('%Y-%m'%S')")}")

print(f"ISO Week Number: {current_datetime.isocalendar().week}")

print(f"Day of Year: {current_datetime.timetuple().tm_yday}")

# print(f"Date with Ordinal: {verbose_time.strftime("%B %dth, %Y")}")
# Helper function to get ordinal day
def ordinal(n: int) -> str:
    if 11 <= (n % 100) <= 13:
        return f"{n}th"
    return f"{n}{ {1: 'st', 2: 'nd', 3:'rd'}.get(n%10, 'th') }"

print(f"Date with Ordinal: {current_datetime.strftime('%B')} {ordinal(int(current_datetime.strftime('%d')))}, {current_datetime.year}")

### Solution 1 from Ardit
#@title Author's Solution 1 (Simple 12/24 toggle) {"display-mode":"form"}
# from datetime import datetime
#
# def ordinal(n: int) -> str:
#     if 11 <= (n % 100) <= 13:
#         suffix = "th"
#     else:
#         suffix = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
#     return f"{n}{suffix}"
#
# fmt = input("Choose time format (12/24): ").strip()
# now = datetime.now()
#
# if fmt == "12":
#     verbose = now.strftime("%A, %B %d, %Y – %I:%M %p")
# else:
#     verbose = now.strftime("%A, %B %d, %Y – %H:%M")
#
# iso_out = now.strftime("%Y-%m-%d %H:%M:%S")
# iso_week = now.isocalendar().week
# doy = now.timetuple().tm_yday
# ord_date = f"{now.strftime('%B')} {ordinal(int(now.strftime('%d')))}, {now.year}"
#
# print("\nCurrent Local Time (Verbose):", verbose)
# print("Current Local Time (ISO):", iso_out)
# print("ISO Week Number:", iso_week)
# print("Day of Year:", doy)
# print("Date with Ordinal:", ord_date)

## SOlution 2 from Ardit with Validation + reusable helpers
#
# from datetime import datetime
#
# def ordinal(n: int) -> str:
#     if 11 <= (n % 100) <= 13:
#         return f"{n}th"
#     return f"{n}{ {1:'st',2:'nd',3:'rd'}.get(n%10,'th') }"
#
# def format_verbose(dt: datetime, mode: str) -> str:
#     return dt.strftime("%A, %B %d, %Y – %I:%M %p" if mode == "12" else "%A, %B %d, %Y – %H:%M")
#
# def dashboard(mode: str) -> None:
#     now = datetime.now()
#     verbose = format_verbose(now, mode)
#     iso_out = now.strftime("%Y-%m-%d %H:%M:%S")
#     iso_week = now.isocalendar().week
#     doy = now.timetuple().tm_yday
#     ord_date = f"{now.strftime('%B')} {ordinal(int(now.strftime('%d')))}, {now.year}"
#     print("\nCurrent Local Time (Verbose):", verbose)
#     print("Current Local Time (ISO):", iso_out)
#     print("ISO Week Number:", iso_week)
#     print("Day of Year:", doy)
#     print("Date with Ordinal:", ord_date)
#
# mode = input("Choose time format (12/24): ").strip()
# if mode not in {"12", "24"}:
#     print("Invalid choice. Defaulting to 24-hour format.")
#     mode = "24"
# dashboard(mode)

'''
Author's Solution 1 keeps everything inline: it asks for the format (12 or 24), builds formatted strings with strftime, and prints the dashboard. It also includes a small ordinal() helper for 1st/2nd/3rd/….

Author's Solution 2 adds input validation and refactors formatting into functions (ordinal, format_verbose, and dashboard). This structure is easier to extend (e.g., adding timezone display or more formats).

Comparison:

Solution 1 is short and perfect for beginners.
Solution 2 is more maintainable and scalable for future features.
Both produce the same outputs; pick the style that fits your learning goals.
'''