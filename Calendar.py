import calendar
yy = int(input("Enter the year (in YYYY form) : "))             # Year (YYYY)
mm = int(input("Enter the month (in M or MM form) : "))         # Month (1,2,3,4,5,6,7,8,9,10,11,12)
# Display the calendar
print(calendar.month(yy,mm))