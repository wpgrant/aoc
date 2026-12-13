def countBoxes(arr):
  total = 0
  maxLen = len(arr[0])
  
  for length in range(maxLen - 1, 0, -1):
    for startRow in range(0, maxLen - length):
      for startCol in range(0, maxLen - length):
        if (arr[startRow][startCol] == "#"
          and arr[startRow][startCol   + length] == "#"
          and arr[startRow + length][startCol] == "#"
          and arr[startRow + length][startCol + length] == "#"):
            total += 1
  
  return total

if __name__ == '__main__':
  #with open('03-tst.txt', 'r') as file:
  with open('03.txt', 'r') as file:
    lines = file.readlines()
    arr = []
    for line in lines:
      arr.append(line.strip())
      
    print( countBoxes(arr) )
