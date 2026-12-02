students = [
    {"name": "Lara",  "age": 23, "track": "AI",   "hours_studied": 40, "scores": [85, 90, 78]},
    {"name": "Omar",  "age": 31, "track": "Data", "hours_studied": 12, "scores": [60, 55, 70]},
    {"name": "Rim",   "age": 27, "track": "AI",   "hours_studied": 55, "scores": [95, 88, 92]},
    {"name": "Karim", "age": 19, "track": "Web",  "hours_studied": 8,  "scores": [50, 65, 40]},
    {"name": "Nour",  "age": 25, "track": "AI",   "hours_studied": 30, "scores": [75, 80, 85]},
    {"name": "Sami",  "age": 35, "track": "Data", "hours_studied": 48, "scores": [88, 91, 79]},
]
# Part one Part 1: Exploring the Data (accessing nested structures)
print(students[0]["name"])  # Output: Lara
print(students[len(students)-1]["name"]) # Output: Sami
print(students[2]["scores"])  # Output: [95, 88, 92]
for student in students:
    print(student["name"],"is",student["age"],"years old ""and studies", student["track"])  # Output: Lara 23, Omar 31, Rim 27, Karim 19, Nour 25, Sami 35
# End of part one .............

# Part 2: Filtering (the most common data operation)
for ai_students_list in students:
    if ai_students_list["track"] == "AI":
        print(ai_students_list)
        
ai_students_list = [x for x in students if x["track"] == "AI"] #list comprehension same but just in one line
print(ai_students_list)  

Morethan30_hours_students_list = [x for x in students if x["hours_studied"] > 30] #list comprehension same but just in one line
print(Morethan30_hours_students_list)

older24_And_Ai_students_list = [x for x in students if x["age"] > 24 and x["track"] == "AI"] #list comprehension same but just in one line
print(older24_And_Ai_students_list)
# End of part two .............

# Part 3: Aggregating (turning many records into one number)
total_age = 0.0
for student in students:
    total_age += student["age"] 
avg_age = total_age / len(students)
print(avg_age)  # avg_age = sum(student["age"] for student in students) / len(students) #same loop  but just in one line

total_hours_studied = 0
for student in students: 
    total_hours_studied += student["hours_studied"]
print(total_hours_studied) #total_hours_studied = sum(student["hours_studied"] for student in students) same loop  but just in one line

for student in students:
    if student["hours_studied"] == max(student["hours_studied"] for student in students):
        print(student["name"], student["hours_studied"])

for student in students: 
    print (student["name"], sum(student["scores"]) / len(student["scores"])) #average score for each student
# End of part three .............    

# Part 4: Transforming (reshaping data into something new)
newlist=[{"name": student["name"], "average_score": sum(student["scores"]) / len(student["scores"])} for student in students]
print(newlist)  

truck_count = {} # declare a dictionary to count the number of students in each track
for student in students:
    track = student["track"]
    if track in truck_count: # ckeck if the track is already in the dictionary
        truck_count[track] += 1 # count the number of students in each track
    else:
        truck_count[track] = 1 # if the track is not in the dictionary, add it with a count of 1
print(truck_count)

unique_tracks_set = set(student["track"] for student in students)
print(unique_tracks_set)
# End of part four .............

# Part 5 : Reusable Functions (don't repeat yourself)
def filter_by_track(students, track):
    return [student for student in students if student["track"] == track] # return a list of students that match the specified track

def average_score(student):
    return sum(student["scores"]) / len(student["scores"])

def top_student(students):
    return max(students, key=lambda student: sum(student["scores"]) / len(student["scores"])) # lambda function to calculate the average score for each student and return the student with the highest average score

def summary(students):
    total_students = len(students)

    total_age = 0
    for student in students:
        total_age += student["age"]
    average_age = total_age / total_students

    tracks = set() # create a set to store unique tracks
    for student in students:
        tracks.add(student["track"]) # add the track to the set (only unique values will be stored in the set)

    return {
        "total_students": total_students,
        "average_age": average_age,
        "tracks": tracks, 
    }
print(filter_by_track(students, "Web")) # check if the function is working correctly by filtering the students by track of any type and printing the result
print(average_score(students[2])) # check if the function is working correctly by calculating the average score for a specific student and printing the result
print (top_student(students)) # check if the function is working correctly by finding the student with the highest average score and printing the result
print(summary(students)) # check if the function is working correctly by generating a summary of the students and printing the result
