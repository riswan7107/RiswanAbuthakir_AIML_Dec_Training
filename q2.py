marks = [78, 35, 92, 40, 61]
marks_tuple = tuple(marks)
print("List:", marks)
print("Tuple:", marks_tuple)
print("List Type:", type(marks))
print("Tuple Type:", type(marks_tuple))
print("Highest Mark:", max(marks))
print("Lowest Mark:", min(marks))
print("Students scored 40 or above:",
      marks.count(40) +
      (marks[0] >= 40) +
      (marks[1] >= 40) +
      (marks[2] >= 40) +
      (marks[4] >= 40))
print("All marks valid:",
      all(0 <= mark <= 100 for mark in marks))
marks[0] = 85
print("Updated List:", marks)


