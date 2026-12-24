age = int(input('ENTER YOUR AGE - '))

if age>=18:
    voterid = int(input('DO YOU HAVE VOTER ID? 1. YES 2. NO'))
    if voterid==1:
        print('CONGRATUALTIONS! YOU CAN VOTE.')
    else:
        print('SORRY! YOU CAN NOT VOTE')
else:
    print(f'GET LOST! GROW UP AND THEN COME FOR VOTING AFTER {18-age} YEARS')