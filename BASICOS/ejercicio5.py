num1=int(input("digite numero1"))
num2=int(input("digite numero2"))
op=input("digite + - * o /")
resultado=0

if(op=='+'):
    resultado=num1+num2
    print("el resulatdo de la suma es:",resultado)
    
if(op=='-'):
    resultado=num1-num2
    print("el resultado de la resta es:",resultado)

if(op=='*'):
    resultado=num1*num2
    print("el resultado de la multiplicacion es:",resultado)
    
if(op=='/'):
    resultado=num1/num2
    print("el resultado de la division es:",resultado)
      
else:
    print("no hay orden de operacion")