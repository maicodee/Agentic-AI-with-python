student_scores =  input("enter the list of scores").split()
highest = int(student_scores[0])
for score in student_scores:
    score = int(score)
    if score > highest:
      highest = score
print(highest)
       