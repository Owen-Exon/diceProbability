
def readFile(path:str):
    lines = []
    with open(path,"r") as f:
        for line in f.readlines():
            lines.append(line)