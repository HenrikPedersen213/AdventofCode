
def solution(file):

    total = 0

    with open(file) as data:
        for z in data:
            highestvalue = [0,0]
            nexthighest = [0,0]
            i = 0
            x = z[:len(z) - 1]

            sorted_x = ''.join(sorted(x))
            highestvalue = [x.index(sorted_x[-1]), (sorted_x[-1])]
            sorted_y = ''.join(sorted(x[highestvalue[0]+1:]))
            if not sorted_y:
                highestvalue = [x.index(sorted_x[-2]), (sorted_x[-2])]
                nexthighest =  [x.index(sorted_x[-1]), (sorted_x[-1])]
            
            else:
                nexthighest = [x.index(sorted_y[-1]), (sorted_y[-1])]
            
            number = highestvalue[1] + nexthighest[1]
            total += int(number)
            
            

    print(total)


    
solution("puzzledata.txt")