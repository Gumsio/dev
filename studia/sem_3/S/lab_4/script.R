data = read.csv("data.csv", sep=';')

#2
# a)
#   population is milk of nursing mothers
#   sample is milk of 20 women
#   measurement is PCB in content of milk
# b)
#   milk - amount of PCB in milk
milk = data$"milk"
milk = na.omit(milk)
mu = mean(milk)
# c)
sigma = sd(milk)
var = sigma^2
# d)
alpha = 0.05
n = length(milk)
L = mu - qt(1-alpha/2, n-1)*sigma/sqrt(n)
R = mu + qt(1-alpha/2, n-1)*sigma/sqrt(n)
c(L,R)
# to make sure
t.test(milk, conf.level = 1-alpha)
# We are 95% sure that interval (L, R) covers the true mean
# e)
alpha = 0.05
# interval for variance
Lvar = (n-1)*var/qchisq(1-alpha/2, n-1)
Rvar = (n-1)*var/qchisq(alpha/2, n-1)
c(Lvar, Rvar)
# interval for standard deviation
Lsig = sqrt(Lvar)
Rsig = sqrt(Rvar)
c(Lsig, Rsig)


#3
# a)
cigarettes = na.omit(data$'cigarettes')
#   population - newly marked cigarettes on the market
#   sample - 15 packs of these cigarettes
#   measurement - nicotine content of cigarettes

mu = mean(cigarettes)
sigma = 0.7
alpha = 0.05
n = length(cigarettes)

L = mu - qnorm(1-alpha/2)*sigma/sqrt(n)
R = mu + qnorm(1-alpha/2)*sigma/sqrt(n)
c(L, R)

# b)
#   len = 2*quant * sd/sqrt(n) <= 0.3
#   n >= (2*quant * sd/0.3)^2
(2*qnorm(1-alpha/2)*sigma/0.3)^2
#   sample should consist of 84 packs of cigarettes

# c)
#   We don't estimate things we know
#   We know the true sd (0.7)


#7
# population - cement
# err = quant * sd/sqrt(n) <= 1
# n >= (quant * sd)^2

var = 25
alpha = 0.05
quant = qnorm(1-alpha/2)
sd = sqrt(var)
(quant * sd)^2
# sample size should be equal 97


#9
t = 3
n = 100
# p - sample proportion
p = t/n
alpha = 0.05

# my formula
quant = qnorm(1-alpha/2)
L = (p - quant * sqrt(p*(1-p)/n))*100
R = (p + quant * sqrt(p*(1-p)/n))*100
c(L,R)
# because L<0 we need to change it a little -> (0, 6.34%)
# We are 95% sure that this interval
# covers the true value of proportion

# binom
binom.test(t, n, conf.level=1-alpha)$conf*100

# prop
prop.test(t, n, conf.level=1-alpha)$conf*100


#13
# a)
alpha = 0.02
err = 0.05
#   guess p=0.5
p = 0.5
#   len =app 2 * quant * sqrt(p*(1-p)/n)
#   err =app quant * sqrt(p*(1-p)/n)
#   n =app quant^2 * p*(1-p)/err^2
quant = qnorm(1-alpha/2)
n = quant^2 * p*(1-p)/err^2
round(n, 0)
#   541 people should be examined to achieve apporximately 98% of confidence

# b)
p = 0.3
quant = qnorm(1-alpha/2)
n = quant^2 * p*(1-p)/err^2
round(n, 0)
#   455 people should be examined









