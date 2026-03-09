#1
materials = read.csv("Reg_1_materials_yield.csv", sep=";")
x = materials$X
y = materials$Y

#a)
cov(x, y)

#b)
cor(x, y)
# correlation is close to 1 so there is a linear positive relation between x and y

#c)
plot(x, y, pch=16)

#d)
line = lm(y~x)
line
#y = 22.4 + 3.6x

#e)
#it will increase by 3.6

#f)
predict(line, data.frame(x=c(15)))

#g)
cor(x, y)^2

#h)
# computed in g)

#i)
# model: y = b + ax
#H0: a=0
#H1: a!=0
anova(line)
# p=0.0004 < 0.05 -> we reject H0


#2
arsenic = read.csv("Reg_2_arsenic.csv", sep =";")
x = arsenic$pH
y = arsenic$arsenic

#a)
cov(x, y)
#there is some negative linear correlation

#b)
cor(x, y)
#very strong negative linear correlation

#c)
plot(x, y, pch=20, col="red")

#d)
line = lm(y~x)
line
#y = 190 - 18x
abline(line, col="blue")

#e)
#decrease by around 18

#f)
predict(line, data.frame(x=c(7.5)))

#g)
predict(line, data.frame(x=c(9)))

#h)
cor(x, y)^2
#90%

#i)
# model: y = b + ax
#H0: a=0
#H1: a!=0
anova(line)
# p=1.5e-9 < 0.01 -> we reject H0


#3
bricks = read.csv("Reg_3_bricks.csv", sep=";")
x = bricks$Air
y = bricks$Dry

#a)
cov(x, y)

#b)
cor(x, y)

#c)
plot(x, y, pch=16)

#d)
line = lm(y~x)
line

#e)
# decrease by 0.92

#f)
predict(line, data.frame(x=c(11)))

#g)
predict(line, data.frame(x=c(23)))


#4
time = read.csv("Reg_4_time_temp.csv", sep=";")
x = time$operation.time
y = time$temperature

#a)
cov(x, y)
cor(x, y)
# the linear correlation is very weak

#b)
plot(x, y, pch=16)

#c)
model = lm(y~x + I(x^2) + I(x^3) + I(x^4) + I(x^5))
model
model$coefficients
a = model$coefficients[6]
b = model$coefficients[5]
c = model$coefficients[4]
d = model$coefficients[3]
e = model$coefficients[2]
f = model$coefficients[1]

curve(a*x^5 + b*x^4 + c*x^3 + d*x^2 + e*x + f, col="darkgreen", add=T)
































