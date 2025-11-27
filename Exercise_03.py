#Data types

name = " my tittle"
print(name.title())
print(name.upper())
print(name.lower())

#Strings
#format-string

first_name = 'rumesh'
last_name = 'silva'
full_name = f"{first_name} {last_name}"
print(full_name)

print(f"Hellow, {full_name.title()}!")

messege = f"Hellow, {full_name.upper()}!!"
print(messege)

#Whitespaces- strip

name = ' sting '
print(name.rstrip())
print(name.lstrip())
print(name.strip())