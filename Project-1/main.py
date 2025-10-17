#get rid of duplicates
student_data = {
    'id1': {
        'name': ['Alice'],
        'age': [20],
        'grade': ['A']
    },
    'id2': {
        'name': ['Bob'],
        'age': [22],
        'grade': ['B']
    },
    'id3': {
        'name': ['Alice'],
        'age': [20],
        'grade': ['A']
    },
    'id4': {
        'name': ['Charlie'],
        'age': [23],
        'grade': ['C']
    },
    'id5': {
        'name': ['Bob'],
        'age': [22],
        'grade': ['B']
    },
    'id6': {
        'name': ['David'],
        'age': [21],
        'grade': ['B']
    }
}
result = {}

for key,value in student_data.items():
    if value not in result.values():
        result[key] = value

print(result)