user_input=input("Enter the problem : ")

equate = "".join(user_input.split())

error = any(True if   equate[k-1] in "+-/*" and equate[k] in "+-/*" else False for k in range(1,len(equate)))

new_equa= []
num =  ""

for char in equate :
    if  char.isdigit() or char ==".":
        num +=char
    else :
        if num :
            new_equa.append(float(num))
            num=""
        if char in "(+-/*)":
            new_equa.append(char)

try :
    new_equa.append(float(num))   
except :
    pass

def evaluate(equation,operator,func):
    while operator in equation:
        no = equation.index(operator)
        try : 
            result = func(equation[no-1],equation[no+1])
        except:
            print("Division by zero")
            return None
        del equation[no-1:no+2]
        equation.insert(no-1,result)
    return equation[0]

def calculate(equation):
    evaluate(equation,"/",lambda a,b : a/b)
    evaluate(equation,"*",lambda a,b : a*b)
    evaluate(equation,"+",lambda a,b : a+b)
    return evaluate(equation,"-",lambda a,b : a-b)
        
def cal_final(equation):
    while "(" in equation or ")" in equation:
        no1 = equation.index("(")
        no2 = equation.index(")")
        result = calculate(equation[no1+1:no2])
        del equation[no1:no2+1]
        equation.insert(no1,result)
    print( calculate(equation))

if error:
    print("you entered the equation wrong")
else:
    cal_final(new_equa)
