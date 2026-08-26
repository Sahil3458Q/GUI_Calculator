import math

def make_eq(user_input):
    eq=[]
    num = ""
    for n,k in enumerate(user_input) :
        if n+1 == len(user_input):
            num+=k
            eq.append(num)
        elif k.isdigit() or k == ".":
            num += k 
        elif k.isspace():
            continue
        else :
            eq.append(num)
            eq.append(k)
            num = ""
    return eq

def solve(eq):
    for k in ["/","*","-","+"]:
        while k in eq:
            pos = eq.index(k)
            if k == "/":
                if float(eq[pos+1]) == 0 :
                    return "Divided by zero"
                    break
                ans = float(eq[pos-1])/float(eq[pos+1])
            elif k == "*":
                ans = float(eq[pos-1])*float(eq[pos+1])
            elif k =="-":
                ans = float(eq[pos-1])-float(eq[pos+1])
            elif k =="+":
                ans = float(eq[pos-1])+float(eq[pos+1])
            del eq[pos-1:pos+2]
            eq.insert(pos-1,str(ans))
    return str(math.floor(float(eq[0]))) if float(eq[0]) == math.floor(float(eq[0])) else eq[0]

def calculate(user_input):
    return solve(make_eq(user_input))


