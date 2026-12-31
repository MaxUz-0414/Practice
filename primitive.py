print("====number====")
# in Pyhton, veriables are named reference!

count = 100
count_type = type(count)
print(f"the count: {count} and type: {count_type}")

result1 = count.bit_count  # method \
result2 = count.numerator  # state
print(result1, result2)


print("==== string ====")

course = "AI Python Fullstack"
result = type(course)
print(f"te type of course: {result}")


result = course.title()
print(f" the result (1):{result}")

result = course.upper()
print(f" the result (2):{result}")

result = course.replace("Fullstack", "Master class")
print(f" the result (3):{result}")
