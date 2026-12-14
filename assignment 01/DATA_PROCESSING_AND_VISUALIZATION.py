import requests
import matplotlib.pyplot as plt

MOCK_API = "https://6b19663e024dcaf4a4c23ac3.mockapi.io/Students"

response = requests.get(MOCK_API,timeout=12)
response.raise_for_status()
data = response.json()


Students_info = {}

for student in data:
    Students_info[student["name"]] = (student["maths"] + student["science"] + student["english"])/3
print(Students_info)


names = Students_info.keys()
marks = Students_info.values()

plt.bar(names,marks)
plt.xlabel("Students")
plt.ylabel("Average Marks")
plt.title("Average Test Scores of Students")

plt.xticks(rotation=45, fontsize=7)
plt.tight_layout()

plt.show()


# python DATA_PROCESSING_AND_VISUALIZATION.py