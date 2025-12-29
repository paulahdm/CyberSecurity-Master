def gcd(x,y):
	if y==0:
		return x
	else:
		return gcd(y,x%y)

def f(x,n):
	return (x*x+1) %n


def pollardrho(a):
	x=2
	y=2
	d=1
	while d==1:
		x=f(x,a)
		y=f(f(y,a,),a)
		d=gcd(abs(x-y),a)

		if d>1 and a>d:
			return d
		if d==a:
			return -1