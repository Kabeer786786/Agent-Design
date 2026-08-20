# Reasoning -> Action -> Observe
# Agent to calculate the sum of only even numbers inside a given list

def think(index, data):
    if data[index]%2==0:
        return True
    return False

def act(action, index, data, result):
    if action:
        result+=data[index]
    return result

def observe(result):
    print(f"The sum of Even numbers : {result}")

def run_agent(data):
    result=0
    for idx, num in enumerate(data):
        is_even = think(idx, data)
        result = act(is_even, idx, data, result)
        observe(result)

data = list(map(int,input("Enter the list with spaces between numbers: ").split()))
if not data:
    data = [1,2,3,4,5,6,7,8,9,10]
run_agent(data)