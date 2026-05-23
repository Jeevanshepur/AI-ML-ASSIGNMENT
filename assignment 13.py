# KNN (K-Nearest Neighbors) works by finding users who have similar preferences.
# In platforms like Netflix, it compares your watching history with other users and recommends movies that similar users liked.

#K = number of nearest neighbors (similar users/items)
#It calculates similarity between users
#Recommends based on closest matches

user_A = [5, 4, 0, 1]  
user_B = [5, 5, 1, 0]
user_C = [1, 0, 5, 4]

def distance(u1, u2):
    total = 0
    for i in range(len(u1)):
        total += (u1[i] - u2[i]) ** 2
    return total ** 0.5

dist_B = distance(user_A, user_B)
dist_C = distance(user_A, user_C)

print("Distance with User B:", dist_B)
print("Distance with User C:", dist_C)

if dist_B < dist_C:
    print("User B is more similar → recommend their movies")
else:
    print("User C is more similar → recommend their movies")