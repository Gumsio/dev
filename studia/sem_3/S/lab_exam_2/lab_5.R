data = read.csv('data_hip.csv', sep=';')

#1
wind = na.omit(data$wind)
alpha = 0.05
#mu_0 - claimed average wind strength
mu_0 = 4
#H0: mu <= mu_0
#H1: mu > mu_0
#critical region: (quant, inf)
X_bar = mean(wind)
S = sd(wind)
n = length(wind)
t = (X_bar - mu_0)/(S/sqrt(n))
# t=2.412
quant = qt(1-alpha, n-1)
#critical region: (1.796, inf)
# t is in the critical region -> we reject H0
# There is sufficient statistical evidance to support the engineer's claim

#2
X = na.omit(data$COP)
#X - COP index value
alpha = 0.01
mu_0 = 3.5
#H0: mu >= mu_0
#H1: mu < mu_0
#critical region: (-inf, -quant)
n = length(X)
X_bar = mean(X)
S = sd(X)
t = (X_bar-mu_0)/(S/sqrt(n))
#t = -1.09
quant = qt(1-alpha, n-1)
#critical region: (-inf, -2.82)
# t is not in the critical region -> no reason to reject H0
# There is not sufficient statistical evidence to support consumer's claim

#3
X = na.omit(data$temperature)
#X - system temperature
alpha = 0.01
mu_0 = 54
X_bar = mean(X)
sigma = 2
n = length(X)
#H0: mu = mu_0
#H1: mu != mu_0
#critical region: (-inf, -quant) U (quant, inf)
Z = (X_bar - mu_0)/(sigma/sqrt(n))
# Z = 1.5
quant = qnorm(1-alpha/2)
# criticale region: (-inf, -2.58) U (2.58, inf)
# Z is not in the critical region -> no reason to reject H0
# There is not sufficient statistical evidence to support the claim that the activation temperature might be different from the declared value
z.test(X, sd=2, mu=54, alternative = "two.sided", alpha=0.01)

#4
X = na.omit(data$depth)
# X - depth of the sea
alpha = 0.05
mu_0 = 870
sigma = 5
n = length(X)
X_bar = mean(X)
#H0: mu = mu_0
#H1: mu != mu_0
Z = (X_bar - mu_0)/(sigma/sqrt(n))
#Z = -0.447
quant = qnorm(1-alpha/2)
#critical region: (-inf, -1.96) U (1.96, inf)
# Z is not in the critical region -> no reason to reject H0
# There is no sufficient statistical evidence to support the claim that the deapth of the sea significantly changed

#5
X = na.omit(data$thickness)
# X - thickness of metal plates
#H0: mu >= mu_0
#H1: mu < mu_0
alpha = 0.05
mu_0 = 0.04
n = 40
# X has unkown distribution but it is a large sample (n>30)
# Z ~ N(0,1)
X_bar = mean(X)
S = sd(X)
Z = (X_bar - mu_0)/(S/sqrt(n))
# Z = -2.01
quant = qnorm(1-alpha)
# critical region: (-inf, -1.64)
# Z is in the critical region -> we reject H0
# There is sufficient statistical evidence to support engineer's claim that the mean thickness of plates is smaller than the nominal thickness

#6
X = na.omit(data$length)
X_bar = mean(X)
mu_0 = 16
sigma = 3
n = 21
alpha = 0.05
#a)
#H0: mu = mu_0
#H1: mu != mu_0
Z = (X_bar - mu_0)/(sigma/sqrt(n))
#Z = 3.61
quant = qnorm(1-alpha/2)
#critical region: (-inf, -1.96) U (1.96, inf)
# Z is in the critical region -> we reject H0
# There is no sufficent statistical evidence to support the claim that mean lenght of cuckoos eggs is the same as the mean length of adopting bird
#b)
#H0: var = var_0
#H1: var != var_0
var_0 = sigma^2
chisq = (n-1)*sd(X)^2/sigma^2
#chisq = 10.72
quant1 = qchisq(alpha/2, n-1)
quant2 = qchisq(1-alpha/2, n-1)
#critical region: (0, 9.59) U (34.17, inf)
# chisq is not in the critical region -> no reason to reject H0
# There is sufficient statistical evidence to support the claim that mean variance of lenght of cuckoos eggs is the same as the mean variance of length of adopting bird
z.test(X, sd=sigma, conf.level=1-alpha)
# we are 95% sure that the interval (17.08, 19.64) covers the value of true population mean

#7
X = na.omit(data$fat)
alpha = 0.05
X_bar = mean(X)
S = sd(X)
n = length(X)
#a)
#H0: mu = mu_0
#H1: mu != mu_0
mu_0 = 1.7
t = (X_bar - mu_0)/(S/sqrt(n))
#t = -1.77
quant = qt(1-alpha/2, n-1)
#critical region: (-inf, -2.26) U (2.26, inf)
# t is not in the critical region -> no reason to reject H0
# there is no sufficient statistical evidence to claim that the mean fat content is not 1.7%
#b)
#H0: var >= var_0
#H1: var < var_0
var = 0.02
chisq = ((n-1)*sd(X)^2)/(var)
#chisq = 5.2
quant = qchisq(alpha, n-1)
#critical region: (0, 3.33)
# chisq is not in the critical region -> no reason to reject H0
# there is no sufficient statistical evidence to claim that the variance of the fat content of milk is smaller than 0.02%

#8
mu_0 = 55
sigma_0 = 18
n = 100
mu = 60
sigma = 20
alpha = 0.01
#H0: mu <= mu_0
#H1: mu > mu_0
Z = (mu-mu_0)/(sigma/sqrt(n))
#Z = 2.5
quant = qnorm(1-alpha)
#critical region: (2.33, inf)
#Z is in the critical region -> we reject H0
# There is sufficient statistical evidence to support the calim that this factory's pollution is against the law in terms of avergae pollution
#H0: var <= var_0
#H1: var > var_0
chisq = (n-1)*sigma^2/sigma_0^2
#chisq = 122.2
quant = qchisq(1-alpha, n-1)
#critical region : (134.6, inf)
#chisq is not in the critical region -> no reason to reject H0
# there is no sufficient statistical evidence to support the calim that this factory's pollution is against the law in terms of standard deviation of pollution

#9
p_0 = 0.9
n = 1100
TT = 1000
p = TT/1100
alpha = 0.05
#H0: p <= p_0
#H1: p > p_0
Z = (p - p_0)/(sqrt(p_0*(1-p_0))/sqrt(n))
#Z = 1.005
quant = qnorm(1-alpha)
#critical region: (1.64, inf)
# Z is not in the critical region -> no reason to reject H0
# there is no sufficient statistical evidence to support the claim that more than 90% of polish population don't read books regularly
binom.test(TT, n, p=p_0, alternative="greater")
prop.test(TT, n, p=p_0, alternative="greater")

#10
n=150
TT = 82
p_0 = 0.4
alpha = 0.01
#H0: p = p_0
#H1: p != p_0
p = TT/n
Z = (p-p_0)/(sqrt(p_0*(1-p_0))/sqrt(n))
#Z = 3.67
quant = qnorm(1-alpha/2)
#critical region: (-inf, -2.57) U (2.57, inf)
#Z is in the critical region -> we reject H0
# There is sufficient statistical evidence to claim that the actual percentage differs from p_0=0.4
binom.test(TT, n, p=p_0, alternative="two.sided")










