import random

n_friends = int(input('Enter the number of friends joining (including you):'))
if n_friends < 1:
    print('\nNo one is joining for the party')
else:
    print('Enter the name of every friend (including you), each on a new line:')
    friends = {}
    for elem in range(0, n_friends):
        name = input()
        friends[name] = 0
    bill = float(input('Enter the total bill value:'))
    lucky = input('Do you want to use "Who is lucky" feature? Write Yes/No:')
    counter = 0
    lucky_num = random.randrange(0, n_friends)
    lucker = ''
    if lucky == "Yes":
        n_friends -= 1
    share = round(bill/n_friends, 2)
    for name in friends:
        if counter == lucky_num and lucky == 'Yes':
            lucker = name
        else:
            friends[name] = share
        counter += 1
    if lucky == 'Yes':
        print(f'{lucker} is the lucky one!')
    else:
        print('No one is going to be lucky')

    print(friends)
