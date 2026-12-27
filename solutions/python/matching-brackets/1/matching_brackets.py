def is_paired(input_string):
    stack = []
    
    bracket_map = {")": "(", "]": "[", "}": "{"}
    open_brackets = set(bracket_map.values())

    for char in input_string:
        if char in open_brackets:
    
            stack.append(char)
        elif char in bracket_map:
    
            if not stack or stack.pop() != bracket_map[char]:
                return False
    

    
    return len(stack) == 0
