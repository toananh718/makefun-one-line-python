print([x for x in range(2,100) if all(x%y for y in range(2,int(x**0.5)+1))])
