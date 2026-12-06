import random

print("Enter the number of friends joining (including you):")
count = int(input())

friends = {}

def bill_split(common_bill_of_friends, count_friends):
    return int(common_bill / count) if common_bill % count == 0 else round(common_bill / count, 2)

if count <= 0:
    print("\nNo one is joining for the party")
else:
    print("\nEnter the name of every friend (including you), each on a new line:")
    for i in range(count):
        name = input()
        friends[name] = 0
    print()

    print("Enter the total bill value:")
    common_bill = int(input())

    print('\nDo you want to use the "Who is lucky?" feature? Write Yes/No:')
    answer = input()

    random.random()
    lucky = ""
    if answer == 'Yes':
        key_list = list(friends.keys())
        lucky = random.choice(key_list)
        print(f"\n{lucky} is the lucky one!")
        bill = bill_split(common_bill, len(key_list) - 1)
        for key in friends.keys():
            if key != lucky:
                friends[key] = bill
            else:
                friends[key] = 0
    elif answer == 'No':
        bill = bill_split(common_bill, count)
        for key in friends.keys():
            friends[key] = bill
        print("\nNo one is going to be lucky")

    print()
    print(friends)
