# Write a program that calculates the grade of a student based on their scores in three subjects. The program should use if-elif-else statements to determine the grade based on the average score. The grade should be calculated as follows:
# - A: Average score >= 90
# - B: Average score >= 80 and < 90
# - C: Average score >= 70 and < 80
# - D: Average score >= 60 and < 70
# - F: Average score < 60

Subject_1 = int(input("Enter your Marks in first Subject: "))
Subject_2 = int(input("Enter your Marks in second Subject: "))
Subject_3 = int(input("Enter your Marks in third Subject: "))

Average = ((Subject_1+Subject_2+Subject_3)/3)

if(Average>=90):
    print("Your Grade is A")
elif(Average>=80 and Average <90):
    print("Your Grade is B")
elif(Average>=70 and Average <80):
    print("Your Grade is C")
elif(Average>=60 and Average <70):
    print("Your Grade is D")
else:
    print("Your Grade is E")