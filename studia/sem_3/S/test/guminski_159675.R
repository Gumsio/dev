# Jakub Gumiński
# 159675
# group 2

#1
data = read.csv("IrisSepalWidth.csv", sep=";", dec=",")
class(data)

#a)
for (type in 1:3){
  name = names(data)
  column = data[,type]
  mean = mean(column)
  median = median(column)
  first_quartile = quantile(column, 0.25)
  third_quartile = quantile(column, 0.75)
  sd = round(sd(column),3)
  var_idx = round(sd^2/mean, 3)
  
  print("")
  print(paste0("Specie: ", name[type]))
  print(paste0("Average width of iris sepal is ", mean))
  print(paste0("Median width of iris sepal is ", median, " - in other words 50% of measured widths are smaller or equal ", median))
  print(paste0(first_quartile, " is bigger than or equal 25% of measured widths"))
  print(paste0(third_quartile, " is bigger than or equal 75% of measured widths"))
  print(paste0("Standard deviation is ", sd))
  print(paste0("Variability index is ", var_idx))
}

#b)

colours = c("red", "yellow", "blue")
par(mfrow=c(2,2))
for (type in 1:3){
  column = data[,type]
  title = paste0("Frequency of widths of flower petals of specie ", names(data)[type])
  hist(column, main=title, xbar="width", col=colours[type])
}

#c)

par(mfrow=c(1,1))
boxplot(data, col=colours)



#2
# A - number of cars with mouldy AC
# A ~ bin(n, p)
p = 0.3
n = 10

#a)
#i)
# P(A = 4)
dbinom(4, n, p)

#ii)
# P(A>=5) = 1 - P(A<5) = 1 - P(A<=4)
1 - pbinom(4, n, p)

#iii)
# P(A<3) = P(A<=2)
pbinom(2, n, p)

#b)
# A ~ bin(n,p) => E(A) = np
E = n*p
E

#c)
# A ~ bin(n,p) => D(A) = sqrt( np(1-p) )
sd = sqrt(n*p*(1-p))
sd



#3
# X - number of damaged roller in conveyor belt
# X ~ EXP(lambda)
mean = 5.3
lambda = 1/mean

#a)
curve(dexp(x, lambda), from=0, to=4*mean) # from o to mean + 3*sd = 4*mean

#b)
#i)
# P(X > 10) = 1 - P(X<=10)
1 - pexp(10, lambda)

#ii)
# P(5<=X<=10) = P(X<=10) - P(X<=5)
pexp(10, lambda) - pexp(5, lambda)

#iii)
D = function(x)(lambda*exp(-lambda*x))
# P(X > 10)
integrate(D, lower=10, upper=Inf)
# P(5<=X<=10)
integrate(D, lower=5, upper=10)



#4
# X - time delay of PKP train
# X ~ N(mu, sigma)
mu = 5
sigma = 2

#a)
#i)
# Y - average time delay of 50 PKP trains
# Y ~ N(mu, sigma/sqrt(n))
n = 50
# P(4.8 <= Y <= 5.1) = P(Y <= 5.1) - P(Y <= 4.8)
new_sigma = sigma/sqrt(n)
pnorm(5.1, mu, new_sigma) - pnorm(4.8, mu, new_sigma)

#ii)
# Z - total time delay of 50 PKP trains
# Z ~ N(n*mu, sqrt(n)*sigma)
n = 50
# P(Z <= 240)
new_mu = n*mu
new_sigma = sqrt(50)*sigma
pnorm(240, new_mu, new_sigma)

#b)

#i)
n=50
means = c()
for (i in 1:200){
  sample = rnorm(n, mu, sigma)
  means = c(means, mean(sample))
}
par(mfrow=c(1,1))
hist(means, freq=F, col="blue")
curve(dnorm(x, mu, sigma/sqrt(n)), add=T, col="red")

#ii)
n=50
sums = c()
for (i in 1:200){
  sample = rnorm(n, mu, sigma)
  sums = c(sums, sum(sample))
}
par(mfrow=c(1,1))
hist(sums, freq=F, col="blue")
curve(dnorm(x, n*mu, sqrt(n)*sigma), add=T, col="red")



#5
# X - drying time of concrete in hours
# X ~ N(mu, sigma)

sample = c(30, 29, 24, 25, 26, 27, 29, 22, 24, 31, 28, 25, 27, 23, 25)
sample_mean = mean(sample)
sample_S = sd(sample)
n=15

#a)
# population - all of the quick-drying concrete produced by this company
# sample - 15 examples of that concrete
# measurement - drying time 

#b)
alpha = 0.05
L = sample_mean - qt(1-alpha/2, n-1)*sample_S/sqrt(n)
R = sample_mean + qt(1-alpha/2, n-1)*sample_S/sqrt(n)
c(L,R)
# we are 95% confident that above interval covers the true population mean

#c)
alpha = 0.04
L = sqrt( (n-1)*sample_S^2/qchisq(1-alpha/2, n-1) )
R = sqrt( (n-1)*sample_S^2/qchisq(alpha/2, n-1) )
c(L,R)
# we are 96% confident that above interval covers the true population standard deviation



#6
n = 1000
unable_n = 120

#a)
phat = unable_n/n

#b)
alpha = 0.1
L = phat - qnorm(1-alpha/2)*sqrt(phat*(1-phat)/n)
R = phat + qnorm(1-alpha/2)*sqrt(phat*(1-phat)/n)
c(L,R)
# we are 90% confident that above interval covers the true population proportion

#c)
alpha = 0.05
err = 0.04
# err = qnorm(1-alpha/2)*sqrt( phat*(1-phat)/n )
# n = (qnorm(1-alpha/2))^2 * phat*(1-phat)/err^2
n = (qnorm(1-alpha/2))^2 * phat*(1-phat)/err^2
# n is a positive integer therefore   ANSWER: n=254
