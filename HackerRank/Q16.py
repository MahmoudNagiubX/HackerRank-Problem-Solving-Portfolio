# Mutations
def mutate_string(string, position, character):
    return string[:position] + character + string[position+1:]
if __name__ == '__main__':
    s = input()
    i = int(input())
    c = input()
    result = mutate_string(s, i, c)
    print(result)