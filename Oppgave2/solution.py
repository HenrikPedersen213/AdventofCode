import textwrap


def solution(file):

    counter = 0

    with open(file) as data:
        for x in data:
            new_data = x.split(",")
        for y in new_data:
            curr_data = y.split('-')
            while int(curr_data[0]) <= int(curr_data[1]):
                target = int(curr_data[0]) 
                if curr_data[0][len(curr_data[0])//2:] == curr_data[0][:len(curr_data[0])//2] and len(curr_data[0]) % 2 == 0:
                    print(curr_data)
                    counter += int(curr_data[0])
                target += 1
                curr_data[0] = str(target)
    print(counter)


    
solution("data.txt")