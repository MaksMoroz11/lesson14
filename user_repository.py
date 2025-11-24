import csv


class User:
    def __init__(self, uid, name, age):
        self.__id = uid
        self.__name = name
        self.__age = age

    def __str__(self):
        return f'[{self.__id}] {self.__name} - {self.__age}'

    @property
    def name(self) -> str:
        return self.__name

    @property
    def age(self) -> int:
        return self.__age

    @property
    def id(self):
        return self.__id


class UserRepository:
    def __init__(self, path):
        self.__path = path

    def get_all(self) -> list:
        users = []
        with open(self.__path, 'r', encoding='UTF-8') as f:
            reader = csv.DictReader(f, ['id', 'name', 'age'])
            for user in reader:
                users.append(User(user['id'], user['name'], user['age']))
        return users

    def get_user(self, uid) -> User:
        users = self.get_all()
        user_founded = None
        for user in users:
            if user.id == 'id': continue
            if int(user.id) == uid:
                user_founded = user
                break
        return user_founded

    def add_user(self, user):
        with open(self.__path, 'r+', newline='', encoding='UTF-8') as f:
            reader = csv.DictReader(f, ['id', 'name', 'age'])
            writer = csv.DictWriter(f, ['id', 'name', 'age'])
            for i in reader:
                if i['id'] == 'id': continue
                if int(i['id']) == user.id:
                    i['name'], i['age'] = user.name, user.age
                    writer.writerows(reader)
                    return
            writer.writerow({'id': user.id, 'name': user.name, 'age': user.age})

    def del_user(self, uid):
        with open(self.__path, 'w', newline='', encoding='UTF-8') as wf, open(self.__path, 'r', newline='', encoding='UTF-8') as rf:
            reader = csv.DictReader(rf, ['id', 'name', 'age'])
            writer = csv.DictWriter(wf, ['id', 'name', 'age'])
            for i, row in enumerate(reader):
                if i != uid-1:
                    writer.writerow(row)




if __name__ == '__main__':
    user_repository = UserRepository('user.csv')
    user_repository.add_user(User(4, 'Jerry', 36))
    print(user_repository.get_user(4))
    user_repository.del_user(4)
    print(user_repository.get_user(4))
