from faker import Faker

faker = Faker()

name = faker.name()
last_name = faker.last_name()

print(name)
print(last_name)


print(name, last_name)
print(f"{name} {last_name}")