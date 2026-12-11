lstNums = {}

def addNumber(num):
  global lstNums
  if num in lstNums:
    lstNums[num] += 1
  else:
    lstNums[num] = 1  
    

if __name__ == '__main__':
  #with open('01-tst.txt', 'r') as file:
  with open('01.txt', 'r') as file:
    lines = file.readlines()
    
    for line in lines:
      addNumber(int(line))
      
    sortedNums = dict(sorted(lstNums.items(), key=lambda x: x[1], reverse=True))
    top3 = list(sortedNums.keys())[:3]
    print(top3[0] * top3[1] * top3[2])