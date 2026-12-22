'''  (Home  work)
Write  a  program  to  determine  area  and  perimeter  of  triangle  and  represent  triangle  by  an  object

1) What  is  the  area  of  triangle ?  ---> sqrt(s * (s - a) * (s - b) * (s - c))

2) What  is  the  formula  for  's' ?  ---> (a + b + c) / 2

3) What  is  the  perimeter  of  triangle ?  ---> a + b + c
'''
import  math

class  triangle:
	
	def  get(self):
		self.a=float(input('enter a:'))
		self.b=float(input('enter b:'))
		self.c=float(input('enter c:'))


		
	def  test(self):
		if self.b+self.a>=self.c and self.a+self.c>=self.b and self.b+self.c>=self.a:
				pass
		else:
				print('Not  a  triangle')
				exit()
	def  area(self):
			s = (self.a + self.b + self.c) / 2
			return   math.sqrt(s*(s-self.a)*(s-self.b)*(s-self.c))
	def  peri(self):
			return  self.a+self.b+self.c
# End of the class
a=triangle() #How  to  create  triangle  class  object
a.get()
a.test()
print('Area : ',   a.area())
print('Perimeter : ',  a.peri())