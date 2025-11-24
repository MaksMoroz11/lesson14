import csv

class User:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    def __str__(self):
        return f'{self.__name} - {self.__age}'

    @property
    def name(self) -> str:
        return self.__name

    @property
    def age(self) -> int:
        return self.__age

class UserRepository:
    def __init__(self, path):
        self.__path = path

    def get_all(self) -> list:
        users = []
        with open(self.__path, 'r') as f:
            reader = csv.reader(f)
            for user in reader:
                users.append(user)
        return users

if __name__ == '__main__':
    user_repository = UserRepository('user.csv')
    print(user_repository.get_all())