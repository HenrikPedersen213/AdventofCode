def solution(file):
    position = 50
    cycles = 0
    nullcounter = 0


    with open(file) as data:
        for x in data:
            
            if x[0:1] == "R":
                turn = int(x[1:])
                position += int(x[1:])
                if position == 0 and  99 > turn > 0:
                    position += turn
                    position = position % 100
                while position > 100:
                    nullcounter += 1
                    position -= 100
                print("input " + str(x) + "position " + str(position) + " nullcounter " + str(nullcounter))
                
            
            if x[0:1] == "L":
                turn = int(x[1:])
                if position == 0 and  99 > turn > 0:
                    position -= turn
                    position = position % 100
                    print("input " + str(x) + "position " + str(position) + " nullcounter " + str(nullcounter))
                else:
                    position -= int(x[1:])
                    while position <= 0:
                        nullcounter += 1
                        position += 100
                    print("input " + str(x) + "position " + str(position) + " nullcounter " + str(nullcounter))
                


    print(nullcounter)
    
    
solution("combination.txt")