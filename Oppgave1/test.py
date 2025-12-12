def solution(file):
    position = 50
    cycles = 0
    nullcounter = 0


    with open(file) as data:
        for x in data:
            cycles = 0
            if x[0:1] == "R":
                position += int(x[1:])
                while position > 100:
                    position -= 100
                    cycles += 1

                nullcounter += cycles
                position = position % 100
                print("input " + str(x) + "position " + str(position) + " nullcounter " + str(nullcounter))

                if position % 100 == 0:
                    nullcounter += 1
                    position = position % 100
                    print("input " + str(x) + "position " + str(position) + " nullcounter " + str(nullcounter))

                
        
            if x[0:1] == "L":
                position -= int(x[1:])
                while position < 0:
                    position += 100
                    cycles += 1
                
                nullcounter += cycles
                position = position % 100
                print("input " + str(x) + "position " + str(position) + " nullcounter " + str(nullcounter))
                
                if position % 100 == 0:
                    nullcounter += 1
                    position = position % 100
                    print("input " + str(x) + "position " + str(position) + " nullcounter " + str(nullcounter))



    print(nullcounter)
    
    
solution("combination.txt")