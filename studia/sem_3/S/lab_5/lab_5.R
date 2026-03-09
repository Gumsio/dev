data = read.csv("data_hip.csv", sep=";")
data

#6
length = data$length
length = na.omit(length)

#a)
mu0 = 16
# H0: mu = mu0
# H1: mu != m0
xbar = mean(length)
S = sd(length)
n = length(length)
t = (xbar - mu0)/(S/sqrt(n))
alpha = 0.05
quant = qt(1-alpha/2, n-1)
# critical region: (-Inf, -2.085964) U (2.085964, +Inf)
# t is in critical region => we reject H0

#b)
#H0: sigma = sigma0
#H1: sigma != sigma0
sigma0 = 3
t = (n-1)*S^2/sigma0^2
alpha = 0.05
quant1 = qchisq(alpha/2, n-1)
quant2 = qchisq(1-alpha/2, n-1)
quant1
quant2
# critical region: (0, 9.59) U (34.17, Inf)
# t is not in critical region => we don't reject H0
library(TeachingDemos)
sigma.test(length, sigmasq=sigma0^2, alternative="two.sided")
L = xbar - quant * S/sqrt(n)
R = xbar + quant * S/sqrt(n)
c(L,R)


#8
#H0: mu <= mu0
#H1: mu > mu0
mu0 = 55
xbar = 60
n = 100
s = 20
z = (xbar - mu0)/(s/sqrt(n))

alpha = 0.01
qunat = qnorm(1-alpha)
# critical region: (2.33, Inf)
# z is in critical region => we should reject H0

#H0: sigma <= sigma0
#H1: sigma > sigma0
sigma0 = 18
chisq = (n-1)*s^2/(sigma0^2)
quant = qchisq(1-alpha, n-1)
# critical region: (134.65, Inf)
# chisq is not in critical region => no reason to reject H0


#9
p0 = 0.9
n = 1100
t = 1000
phat = t/n
alpha = 0.05
#H0: p <= p0
#H1: p > p0
z = (phat - p0)/(sqrt(p0 * (1-p0))/sqrt(n))
quant = qnorm(1-alpha)
quant
# critical region: (1.64, Inf)
# z is not in critical region => no reason to reject H0

binom.test( t, n, p=p0, alternative="greater" )
prop.test( t, n, p=p0, alternative="greater" )









