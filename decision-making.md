Decision making / Control Flow
- Condition Based decision making
    i. if statements
    ii. if-else statements
    iii. if-elif-else statements (Ladder)
    iv. nested conditions

- Choice Based decision Making
    i. match statement

_____________________________________

if CONDITION:
    statement 1
    statement 2
    ...
    statement N
_____________________________________

if CONDITION:
    statement 1
    statement 2
    ...
    statement N
else:
    statement 1
    statement 2
    ...
    statement N
_____________________________________

if CONDITION:
    statement 1
    statement 2
    ...
    statement N
elif CONDITION:
    statement 1
    statement 2
    ...
    statement N
elif...N
else:
    statement 1
    statement 2
    ...
    statement N
_____________________________________

if CONDITION:
    if CONDITION:
        statement 1
        statement 2
        ...
        statement N
    else:
        statement 1
        statement 2
        ...
        statement N
else:
    statement 1
    statement 2
    ...
    statement N
_____________________________________


match CHOICE:
    case 1:
        statement 1
        statement 2
        ...
        statement N
    
    case 2:
        statement 1
        statement 2
        ...
        statement N
    ...
    case N:
        statement 1
        statement 2
        ...
        statement N
    
    case _:
        statement 1
        statement 2
        ...
        statement N