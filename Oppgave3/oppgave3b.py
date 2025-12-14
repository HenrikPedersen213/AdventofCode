
def solution(file):
    #doesnt work yet :(
    total = 0
    buffer = ""
    target = "0"
    with open(file) as data:
        for z in data:
            highestvalue = []
            i = 1
            x = z[:len(z) - 1]

            
            for number1 in x:
                buffer = ""
                
                buffer += number1
                for number2 in x[i:]:
                    buffer += number2
                    if int(target) <= int(buffer):
                        target = buffer
                    if len(buffer) > 11:
                        print(target)
                        total += int(target)
                        target = "0"
                        break
                    else:
                        pass

                i += 1
                
            
            

    print(total)


    
solution("puzzledata.txt")