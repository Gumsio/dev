#1

rbinom(1, 30, 0.3)


#2

library(arm)
nums = rbinom(20, 30, 0.3)
discrete.histogram(nums)


#3

# S - number of polluted wells
# S ~ bin(n, p)
n=5
p=0.3

#a) P(S=3)
dbinom(3, n, p)

#b) P(S>=3) = 1 - P(S<3) = 1 - P(S<=2)
1 - pbinom(2, n, p)

#c) P(S<=2)
pbinom(2, n, p)


#6

#X - magnitude of an earthquake'
lambda = 1/2.4
curve(dexp(x, lambda), from=0, to=10)

#a) P(X>3) = 1 - P(X<=3)
1 - pexp(3, lambda)

#b) P(2<X<3) = P(X<3) - P(X<2)
pexp(3, lambda) - pexp(2, lambda)

D = function(x){lambda * exp(-lambda*x)}
integrate(D, 3, Inf)
integrate(D, 2, 3)

E = function(x){x * D(x)}
integrate(E, 0, Inf)


#7

# R - resistance of a wire
# R ~ N(mu, sigma)
mu = 0.13
sigma = 0.005
curve(dnorm(R, mu, sigma), from=mu-3*sigma, to=mu+3*sigma)

# P(0.12<R<0.14)
pnorm(0.14, mu, sigma) - pnorm(0.12, mu, sigma)


#8

# T - paint drying time
# T ~ N(mu, sigma)
mu = 120
sigma = 15
curve(dnorm(x, mu, sigma), from=mu-3*sigma, to=mu+3*sigma)

# P(110<T<135)
pnorm(135, mu, sigma) - pnorm(110, mu, sigma)


#11
# X - number of students taking financial aid
# X ~ bin(n, p)
n = 100
p = 0.25

# P(X<=15)
pbinom(15, 100, 0.25)

# X ~app N(mu, sigma)
sigma = sqrt(n*p*(1-p))
mu = n*p
pnorm(15, mu, sigma)


#15
# X - cholesterol level of workers
# X ~app N(mu, sigma)
mu = 202
sd = 14
sigma = 14/sqrt(64)

# P(198<X<206)
pnorm(206, mu, sigma) - pnorm(198, mu, sigma)


#16
# X - streangth of a rope
# X ~ unknown
mu = 0.5
sd = 0.2
# Y - streangth of n ropes
# Y ~app N(n*mu, sqrt(n)*sd)
n = 100

# P(Y>47)
1 - pnorm(47, n*mu, sqrt(n)*sd)






