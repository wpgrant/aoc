global lastChar

def getNewMap(map):
  newMap = ""
  for char in ['r', 'v', 'b', 'g', 'y', 'o']:
    cnt = map.count(char)
    newMap += ''.join([char] * cnt)
    
  return newMap

def getDistance(newChar):
  global lastChar
  
  progLocs = { "r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5 }
  distance = progLocs[newChar] - progLocs[lastChar]
  if distance <= 0:
    distance = 6 - abs(distance)
  lastChar = newChar
    
  return distance

if __name__ == '__main__':
  #with open('02-tst2.txt', 'r') as file:
  with open('02.txt', 'r') as file:
    maps = file.readlines()
    
    for map in maps:
      newMap = getNewMap(map.strip())
      
      lastChar = "r"
      totalDistance = 0
      for char in newMap:
        totalDistance += getDistance(char)
      
      print(totalDistance)
      