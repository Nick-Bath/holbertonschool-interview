#!/usr/bin/python3


"""Prime number game"""


def isWinner(x: int, nums: list) -> str:
    """Runs gameloop for Prime Game"""
    round = 0

    mariaPoints = 0
    benPoints = 0
    mariaTurn = True

    roundStart = False

    while round < x:
        #game setup logic
        if not roundStart:
            n = nums[round]
        
            if n in nums:
                gameList = []
                for x in range(1, n + 1):
                    gameList.append(x)
                    roundStart = True
                if len(gameList) == 1:
                    benPoints += 1
                    print(f"Round Over - Maria Points: {mariaPoints} / Ben Points: {benPoints}")
                    break
            else:
                n = int(input("Please select a number in the list: "))

        if roundStart:
            #round logic
            print(gameList)
            guess = int(input("Select a prime: "))
            if guess in gameList:
                if isPrime(guess):
                    for num in gameList:
                        if num % guess == 0:
                            gameList.remove(num)
                            #check if their are remaining prime numbers in gamelist
                            primesLeft = []
                            for num in gameList:
                                if isPrime(num):
                                    primesLeft.append(True)
                                else:
                                    primesLeft.append(False)
                            #go to next turn or award points
                            if True in primesLeft:
                                if mariaTurn:
                                    mariaTurn = False
                                else:
                                    mariaTurn = True
                                continue
                            else:
                                if mariaTurn:
                                    mariaPoints += 1
                                    round += 1
                                    roundStart = False
                                else:
                                    benPoints += 1
                                    round += 1
                                    roundStart = False
                                print(f"Round Over - Maria Points: {mariaPoints} / Ben Points: {benPoints}")

            else:
                print("Select a valid prime: ")

    if mariaPoints == benPoints:
        return None
    elif mariaPoints > benPoints:
        return "Maria"
    else:
        return "Ben"


def isPrime(n: int):
    """Returns True if n is a prime number else False"""
    if n <= 1:
        return False
    
    # Check for factors from 2 up to the square root of n
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
            
    return True
