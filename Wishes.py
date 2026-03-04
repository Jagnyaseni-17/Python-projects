import time
t=time.strftime('%H:%M:%S')
hour=int(time.strftime('%H'))

#hour=int(input("Enter hour: "))
print(hour)

name=input('Hello ! What is your name ?\nEnter your name: ')

if(hour>=4 and hour<12):
    print('Good Morning', name , '!!!')
elif(hour>=12 and hour<17):
    print('Good Afternoon', name , '!!!')
elif(hour>=17 and hour<21):
    print('Good Evening', name , '!!!')
elif(hour>=21 and hour<4):
    print('Good Night', name , '!!!')