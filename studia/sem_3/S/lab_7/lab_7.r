setwd("C:\\Users\\jgumi\\OneDrive\\Pulpit\\local\\programy_studia\\sem_3\\S\\lab_7")

#1
pressure = read.csv("Anova_pressure.csv", sep=';')
results = c(pressure$Low, pressure$Moderate, pressure$Strong, pressure$VeryStrong)
treatments = rep(names(pressure), each=length(pressure$Low))
data.frame(results, treatments)

# anova needs all the variences to be equal - we first need to check it with barlett.test()

#H0: var1 = var2 = var3 = var4
#H1: not all variances are equal
bartlett.test(results~treatments)
# pval = 0.5 > 0.05=alpha -> no reason to reject H0
# we can assume all the variances are equal

# H0: mu1 = mu2 = mu3 = mu4
# H1: not all means are equal
model = lm(results~treatments)
anova(model)
# pval = 0.097 > 0.05=alpha -> no reason to reject H0
# data supports that means are equal

# QUESTION:
# Does the pressure have an effect on the yield of final product?
# ANS:
# No. Because means are equal, change in pressure has no effect.


#2
oil = read.csv("Anova_oil.csv", sep=";")
results = c(oil$Explosive.fracture, oil$WaterInjection, oil$SteamInjection, oil$ControlledPumping)
tests = rep(names(oil), each=length(oil$Explosive.fracture))
data.frame(results, tests)

#H0: var1 = var2 = var3 = var4
#H1: not all variances are equal
bartlett.test(results~tests)
# pval = 0.95 > 0.05=alpha -> no reason to reject H0
# we can assume that variances are equal

#H0: mu1 = mu2 = mu3 = mu4
#H1: not all means are equal
model = lm(results~tests)
anova(model)
# pval = 0.6 > 0.05=alpha -> no reason to reject H0
# data supports that means are equal

# QUESTION:
# Can the engineer conclude that some secondary treatments might be better than others
# ANSWER:
# NO. Because means are equal, different tests won't change the results


#3
micrometers = read.csv("Anova_micrometer.csv", sep=";")
micro1 = na.omit(micrometers$micro1)
micro2 = na.omit(micrometers$micro2)
micro3 = na.omit(micrometers$micro3)
results = c(micro1, micro2, micro3)
treatments = c(rep(names(micrometers)[1], length(micro1)),
               rep(names(micrometers)[2], length(micro2)),
               rep(names(micrometers)[3], length(micro3)))
data.frame(results, treatments)

#H0: var1 = var2 = var3
#H1: not all variances are equal
bartlett.test(results ~ treatments)
# pval = 0.15 > 0.05=alpha -> no reason to reject H0
# data supports that variances are equal

#H0: mu1 = mu2 = mu3
#H1: not all means are equal
model = lm(results ~ treatments)
anova(model)
# pval = 0.069 > 0.05=alpha -> no reason to reject H0
# data supports that means are equal

# QUESTION:
# Can the choice of the micrometer have an effect on the measurement?
# ANSWER: 
# No, because means are equal


#4
#a)
traps = read.csv("Anova_traps.csv", sep=";")
traps
results = c(traps$scattered, traps$concentrated, traps$host.plant, traps$aerial, traps$ground)
treatments = rep(names(traps), each=length(traps$scattered))
data.frame(results, treatments)

#H0: var1 = var2 = var3 = var4 = var5
#H1: all variances are not equal
bartlett.test(results ~ treatments)
# pval = 0.068 > 0.05 = alpha -> no reason to reject H0
# data suports that variances are equal

#H0: mu1 = mu2 = ... = mu5
#H1: not all variances are equal
model = lm(results ~ treatments)
anova(model)
# pval = 3.3e-9 < 0.05 = alpha -> we reject H0
# data does not support that all  means are equal

# QUESTION:
# Can the location strategy have an effect on the number of gypsy moth trapped?
# ANSWER:
# YES, because the means are not always equal

#b)
#H0: pair of means equal
#H1: pair of means is not equal
TukeyHSD(aov(results~treatments), ordered=TRUE)
# scattered-ground:         pval = 0.11 > 0.05 = alpha
# concentrated-host.plant:  pval = 0.16 > 0.05 = alpha
# aerial-host.plant:        pval = 0.11 > 0.05 = alpha
# aerial-concentrated:      pval = 0.999 > 0.05 = alpha
# There are 2 groups: (scattered, ground) and (aerial, host.plant, concentrated)
# H0 is supported by data


#5
#a)
sportsmen = read.csv("Anova_sportsmen.csv", sep=";")
results = c(sportsmen$NonSmokers, sportsmen$LightSmokers, sportsmen$MediumSmokers, sportsmen$HeavySmokers)
treatments = rep(names(sportsmen), each=length(sportsmen$NonSmokers))
data.frame(results, treatments)

#H0: var1 = var2 = var3 = var4
#H1: not all variances are equal
bartlett.test(results ~ treatments)
# pval = 0.85 > 0.05 = pval -> there is no reason to reject H0
# data supports that varainces are equal

#H0: mu1 = mu2 = mu3 = mu4
#H1: not all means are equal
model = lm(results ~ treatments)
anova(model)
# pval = 0.004 < 0.05 = alpha -> we reject H0
# data does not support that means are equal

#b)
#H0: pair of means equal
#H1: pair of means is not equal
TukeyHSD(aov(results~treatments), ordered=TRUE)























