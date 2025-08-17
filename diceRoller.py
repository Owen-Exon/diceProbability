import re
import itertools
# import pandas as pd

def readFile(path:str) -> list[str]:
    lines = []
    with open(path,"r") as f:
        for line in f.readlines():
            lines.append(line.replace("\n",""))
    return lines            

def expandDice(*dices):
    for i in dices:
        pass

dices = []
maxDice = 0

lines = readFile("input.txt")

newLines = []
for line in lines:
    commands = line.split(" ")
    newCommands = ""
    for command in commands:
        if re.match("\\d+d\\d+",command):
            dindex = command.index("d")
            nums = list(range(1,int(command[dindex+1:])+1))
            numOfDice = int(command[:dindex])
            for i in range(numOfDice):
                dices.append(nums)
            command = "DICE + "*(numOfDice-1) + "DICE"
        elif re.match("d\\d+",command):
            nums = list(range(1,int(command[dindex+1:])+1))
            dices.append(nums)
            command = "DICE"
        newCommands += command + " "
    newLines.append(newCommands)

permutations = list(itertools.product(*dices))

results = []
uniqueResults = []

for line in newLines:
    for permutation in permutations:
        tempLine = line
        for dice in permutation:
            tempLine = tempLine.replace("DICE",str(dice),1)
        result = eval(tempLine)
        results.append(result)
        if result not in uniqueResults:
            uniqueResults.append(result)

# df = pd.DataFrame(zip(permutations,results))
print(results)
