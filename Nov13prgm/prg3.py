p=eval(input("enter principle:"))
t=eval(input("enter time:"))
r=eval(input("enter rate of interest:"))
si=p*t*r/100
ci=p*(1+r/100)**t-p
print(f"simple interest:{si:.2f}")
print(f"compund interest:{ci:.2f}")