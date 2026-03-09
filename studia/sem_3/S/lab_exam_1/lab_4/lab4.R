data=read.csv("data_est.csv", sep=";")

#1
#a)
# population - all synthetic diamonds produced
# sample - 12 synthetic diamonds chosen
# measurements - weight in carats of chosen diamonds

#b)
diamonds = na.omit(data$diamonds)
mu = mean(diamonds)

#c)
alpha = 0.05
S = sd(diamonds)
n=12
L = mu - qt(1-alpha/2, n-1)*S/sqrt(n)
R = mu + qt(1-alpha/2, n-1)*S/sqrt(n)
c(L,R)
# we are 95% confident that the above interval covers the true mean

#e)
var(diamonds)
S=sd(diamonds)

#f)
alpha = 0.05
Lvar = (n-1)*S^2/qchisq(1-alpha/2, n-1)
Rvar = (n-1)*S^2/qchisq(alpha/2, n-1)
c(sqrt(Lvar),sqrt(Rvar))
# we are 95% confident that the above interval covers the true standard deviation


#2
#a)
# population - all nursing mothers
# sample - 20 nursing mothers
# measurements - ppm of PCB in milk of nursing mothers

#b)
milk = na.omit(data$milk)
mu = mean(milk)

#c)
var = var(milk)
S = sd(milk)

#d)
alpha = 0.05
n=20
L = mu - qt(1-alpha/2, n-1)*S/sqrt(n)
R = mu + qt(1-alpha/2, n-1)*S/sqrt(n)
c(L,R)

#e)
alpha = 0.05
n=20
L = (n-1)*S^2/qchisq(1-alpha/2, n-1)
R = (n-1)*S^2/qchisq(alpha/2, n-1)
c(L,R)
c(sqrt(L), sqrt(R))


#3
# population - newly marked cigarette packs
# sample - 15 of those packs
# measurement - nicotine content

nicotine = data$cigarettes
nicotine = na.omit(nicotine)

sigma = 0.7

#a)
alpha = 0.05
mu = mean(nicotine)
n=15
L = mu - qnorm(1-alpha/2)*sigma/sqrt(n)
R = mu + qnorm(1-alpha/2)*sigma/sqrt(n)
c(L,R)
# We are 95% confident that the above interval covers the true population mean

#b)
# R-L = 2qnorm(1-alpha/2)*sigma/sqrt(n) = d
# n = (2qnorm(1-alpha/2)*sigma/d)^2
d = 0.3
n = (2*qnorm(1-alpha/2)*sigma/d)^2
# n is positive integer so we take only integer part
# n = 83 <--- ANSWER 

#c)
sd(nicotine)


#4
sigma = 3
x = c(17,21,20,18,19,22,20,21,16,19)
n = 10
alpha = 0.05
xbar = mean(x)
L = xbar - qnorm(1-alpha/2)*sigma/sqrt(10)
R = xbar + qnorm(1-alpha/2)*sigma/sqrt(10)
c(L,R)


#8
sigma = 0.3
alpha = 0.1
err = 0.1
# R-L = 2*qnorm(1-alpha/2)*sigma/sqrt(n) = 2*err
# n = (qnorm(1-alpha/2)*sigma/err)^2
n = (qnorm(1-alpha/2)*sigma/err)^2
# n is positive integer so n=25

alpha=0.01
n = (qnorm(1-alpha/2)*sigma/err)^2
# n is positive integer s n=60


#12
n = 1000
unemp = 122
alpha = 0.1
phat = unemp/n
L = phat-qnorm(1-alpha/2)*sqrt(phat*(1-phat)/n)
R = phat+qnorm(1-alpha/2)*sqrt(phat*(1-phat)/n)
c(L,R)
# We are 90% confident that the interval above covers the true population proportion 


#13
err = 0.05
alpha=0.02
#a)
p=0.5
# 2err = R-L = 2*qnorm(1-alpha/2)*sqrt(p*(1-p)/n)
# n = [qnorm(1-alpha/2)]^2*p*(1-p)/err^2
n = (qnorm(1-alpha/2))^2*p*(1-p)/err^2
# n is positive integer so n=541

#b)
p=0.3
n = (qnorm(1-alpha/2))^2*p*(1-p)/err^2
# n is positive integer so n=455




