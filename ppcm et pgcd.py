def error(i):
	g=0
	while g==0 :
		k=input(f"Entrez {i} : ")
		try :
			g=int(k)
		except :
			print("ERROR")
	print("")
	return g

a=error("a")
u=a
b=error("b")
v=b
if int(v)>int(u):
	r=14
	while r!=0 :
		r=int(v)%int(u)
		v=u
		u=r
	print(f"pgcd ( {a} ; {b} ) = {v}")
	ppcm=int(a)*int(b)/int(v)
else :
	r=17
	while r!=0 :
		r=int(u)%int(v)
		u=v
		v=r
	print(f"pgcd ( {a} ; {b} ) = {u}")
	ppcm=int(a)*int(b)/int(u)
print("")
print(f"ppcm ( {a} ; {b} ) = {ppcm}")