#Variables

print("Hello world")
print("Hellow", ",","world","!")
print(len("Hellow!"))

first_name = 'Rumesh'
last_name = 'De Silva'
country = 'Sri Lanka'
age = 25 
skills = ['CSS', 'Python']
personal_info = {
    'firstname' : 'rumesh',
    'lastname' : 'de silva',
    }

print('firstname', first_name)
print('first name lenght:', len(first_name))
print('Skills:', skills)
print('Personal Infor', personal_info)

#Declearing multiple variables in one line

first_name, last_name, age, country = 'Rumesh', 'De Silva', 25, 'Sri Lanka'

print('First Name:', first_name)
print('Last Name:', last_name)

print('First name is', first_name, 'last name is', last_name, 'and age is ', age)

#Getting user inputs

print('Enter name')
first_name = input()

print('First name is:', first_name)
print(type(first_name))



