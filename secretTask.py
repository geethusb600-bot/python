secret_code = 7
chance_limit = 3
chance_count = 0


while (chance_count < chance_limit):
    guess = int(input('enter your number: '))
    if guess == secret_code:
        print('you won')
        break
    chance_count += 1
    # if chance_count == 3:
    #     print('you lose')
else:
    print('you lose')