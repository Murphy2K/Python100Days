# 🚨 Don't change the code below 👇
student_heights = input("Input a list of student heights ").split()
for n in range(0, len(student_heights)):
  student_heights[n] = int(student_heights[n])
# 🚨 Don't change the code above 👆


#Write your code below this row 👇

kokku = 0
for pikkus in student_heights:
  kokku = kokku + pikkus
print(kokku)

mitu = 0
for arv in student_heights:
  mitu = mitu + 1
print(mitu)

keskmine =round(kokku / mitu)
print("Keskmine pikkus: " + str(keskmine))
