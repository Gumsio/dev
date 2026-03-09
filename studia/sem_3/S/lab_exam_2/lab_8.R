#1
data = read.csv("Reg_1_materials_yield.csv", sep=";")
x = data$X
y = data$y

#a)
cov(x, y)

#b)
cor(x, y)
# there is a strong positive linear correlation between x and y

#c)
plot(x, y, pch=16)

#d)
line = lm(y~x)
line
# y = 22.4 + 3.6x
abline(line, col="blue")

#e)
# it will increase by 3.6

#f)
22.4 + 3.6*15

#h)
cor(x, y)^2

#i)
#y = ax + b
#H0: a=0
#H1: a!=0
anova(line)
# F=32.3
# pval=0.005 < alpha=0.05 -> we reject H0
# There is a linear correlataion between y and x


#2
data = read.csv("Reg_2_arsenic.csv", sep=";")
x = data$pH
y = data$arsenic

#a)
cov(x,y)

#b)
cor(x,y)
# there is strong negative linear corelation between x and y

#c)
plot(x, y, pch=16)

#d)
line = lm(y~x)
line
# y = 190 - 18x
abline(line, col="blue")

#h)
cor(x,y)^2

#i)
#y = ax + b
#H0: a=0
#H1: a!=0
anova(line)
#F=150
#pval=1.6e-9 < alpha=0.05 -> reject H0


#4
data = read.csv("Reg_4_time_temp.csv", sep=";")

















