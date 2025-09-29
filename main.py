# String Showcase: My Basic Info
from pyscript import display, document


def b_function(e):
    b_name = document.getElementById('name').value
    b_age = document.getElementById('age').value
    b_school = document.getElementById('school').value

    display(f'', target='output') 


student_profile_notes = '''
Student Profile
Name: {b_name}
Age: {b_age}
School: {b_school}

{b_name} is currently {b_age} years old and studies at {b_school}
This information was gathered through input fields and displayed using
a multiline string in Python via PyScript.
'''

# display(student_profile_notes)
print(student_profile_notes)


sample_string2 = 'Operation\r Brotherhood'

print(sample_string2)