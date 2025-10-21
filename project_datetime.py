"""
Project for Week 4 of "Python Programming Essentials".
Collection of functions to process dates.

Be sure to read the project description page for further information
about the expected behavior of the program.
"""

import datetime

def days_in_month(year, month):
    """
    Inputs:
      year  - an integer between datetime.MINYEAR and datetime.MAXYEAR
              representing the year
      month - an integer between 1 and 12 representing the month

    Returns:
      The number of days in the input month.
    """
    
    #December (12) is put separately because there is no month 13.
    if month == 12:
        return 31
    else:
        return (datetime.date(year, month + 1, 1) - datetime.date(year, month, 1)).days
    

def is_valid_date(year, month, day):
    """
    Inputs:
      year  - an integer representing the year
      month - an integer representing the month
      day   - an integer representing the day

    Returns:
      True if year-month-day is a valid date and
      False otherwise
    """  

    #conditionals to check if year, month and day are valid
    if year >= datetime.MINYEAR and year <= datetime.MAXYEAR and month >= 1 and month <= 12: 
        if 1 <= day <= days_in_month(year, month):
            return True
        else:
            return False
    else:
        return False
    

def days_between(year1, month1, day1, year2, month2, day2):
    """
    Inputs:
      year1  - an integer representing the year of the first date
      month1 - an integer representing the month of the first date
      day1   - an integer representing the day of the first date
      year2  - an integer representing the year of the second date
      month2 - an integer representing the month of the second date
      day2   - an integer representing the day of the second date

    Returns:
      The number of days from the first date to the second date.
      Returns 0 if either date is invalid or the second date is
      before the first date.
    """
        
    #check validity first
    if is_valid_date(year1, month1, day1) == False:
        return 0
    elif is_valid_date(year2, month2, day2) == False:
        return 0
    
    date1 = datetime.date(year1, month1, day1)
    date2= datetime.date(year2, month2, day2)
    
    #compute the diference as days when date2 is after day1
    if (date2 - date1).days < 0:
        return 0
    else:
        return((date2-date1).days)
    
    
def age_in_days(year, month, day):
    """
    Inputs:
      year  - an integer representing the birthday year
      month - an integer representing the birthday month
      day   - an integer representing the birthday day

    Returns:
      The age of a person with the input birthday as of today.
      Returns 0 if the input date is invalid or if the input
      date is in the future.
    """
    
    #compute the validity of date first and then the age as days
    if is_valid_date(year, month, day) is False:
        return 0
    elif datetime.date(year, month, day) > datetime.date.today():
        return 0
    else:
        return (datetime.date.today() - datetime.date(year, month, day)).days
