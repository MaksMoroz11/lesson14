from user_repository import *

if __name__ == '__main__':
    user_repository = UserRepository('user.csv')
    users = user_repository.get_all()
    for user in users:
        print(user)