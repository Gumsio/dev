#1
pressure = read.csv("Anova_pressure.csv", sep=";")
results = c(pressure$Low, pressure$Moderate, pressure$Strong, pressure$VeryStrong)
tests = rep(names(pressure), each=length(pressure$Low))
data.frame(results, tests)

#H0: var1 = var2 = var3 = var4
#H1: not all variances are equal
bartlett.test(results~tests)
# pval=0.5 > alpha=0.05 -> no reason to reject H0
# we can assume all variances are equal

#H0: mu1 = mu2 = mu3 = mu4
#H1: not all means are equal
model = lm(results~tests)
anova(model)
#pval=0.097 > alpha=0.05 -> no reason to reject H0
# data supports that means are equal

#QUESTION: Does the pressure have an effect on the yield of final product?
#ANSWER: NO - means are equal so there is no impact from difference in pressure


#2
oil = read.csv("Anova_oil.csv", sep=";")
results = c(oil$Explosive.fracture, oil$WaterInjection, oil$SteamInjection, oil$ControlledPumping)
tests = rep(names(oil), each=length(oil$Explosive.fracture))
data.frame(results, tests)

#H0: var1 = var2 = var3 = var4
#H1: not all variances are equal
bartlett.test(results~tests)
# pval=0.949 > alpha=0.05 -> no reason to reject H0
# data supports that variances are equal

#H0: mu1 = mu2 = mu3 = mu4
#H1: not all means are equal
model = lm(results~tests)
anova(model)
# pval=0.601 > alpha=0.05 -> no reason to reject H0
# data supports that means are equal

#QUESTION: Can the engineer conclude that some secondary treatments might be better than others?
#ANSWER: NO - because means are equal there is no difference in results when different treatments are performed


#3
micro = read.csv("Anova_micrometer.csv", sep=";")
micro1 = na.omit(micro$micro1)
micro2 = na.omit(micro$micro2)
micro3 = na.omit(micro$micro3)
results = c(micro1, micro2, micro3)
tests = c(rep(names(micro)[1], each=length(micro1)),
          rep(names(micro)[2], each=length(micro2)),
          rep(names(micro)[3], each=length(micro3)))
data.frame(results, tests)

#H0: var1 = var2 = var3
#H1: not all variances are equal
bartlett.test(results~tests)
# pval=0.148 > alpha=0.05 -> no reason to reject H0
# data suports that variances are equal

#H0: mu1 = mu2 = mu3
#H1: not all means are equal
model = lm(results~tests)
anova(model)
# pval=0.069 > alpha=0.05 -> there is no reason to reject H0
# data supports that means are equal

#QUESTION: Can the choice of the micrometer have an effect on the measurement?
#ANSWER: NO - because means are equal there should be no impact on results from different micrometers


#4
traps = read.csv("Anova_traps.csv", sep=";")
results = c(traps$scattered, traps$concentrated, traps$host.plant, traps$aerial, traps$ground)
tests = rep(names(traps), each=length(traps$scattered))
data.frame(results, tests)

#H0: var1 = var2 = ... = var5
#H1: not all variances are equal'
bartlett.test(results~tests)
# pval=0.068 > alpha=0.05 -> no reason to reject H0
# data supports that variances are equal

#H1: mu1 = mu2 = ... = mu5
#H1: not all means are equal
model = lm(results~tests)
anova(model)
# pval = 3.3e-9 < alpha=0.05 -> we reject H0
# there is sufficient statistical evidence that means are not equal

#QUESTION:  Can the location strategy have an effect on the number of gypsy moth trapped?
#ANSWER: YES - because means are not equal some traps work better than others

#H0: pair of means is equal
#H1: pair of means is not equal
TukeyHSD(aov(results~tests), ordered=TRUE)
# scattered-ground pval > alpha
# concentrated-host.plant pval > alpha
# aerial-host.plant pval > alpha
# aerial-concentrated pvak > alpha

# There are 2 groups:
# scattered   and   concentrated
# ground            host.plant
#                   aerial


#5
sports = read.csv("Anova_sportsmen.csv", sep=";")
results = c(sports$NonSmokers, sports$LightSmokers, sports$MediumSmokers, sports$HeavySmokers)
tests = rep(names(sports), each=length(sports$NonSmokers))
data.frame(results,tests)

#H0: var1 = var2 = var3 = var4
#H1: not all variances are equal
bartlett.test(results~tests)
# pval=0.85 > alpha=0.05 -> no reason to reject H0
# data supports that all variances are equal

#H0: mu1 = mu2 = mu3 = mu4
#H1: not all means are equal
model = lm(results~tests)
anova(model)
# pval=0.004 < alpha=0.05 -> we reject H0
# data does not support that all means are equal

TukeyHSD(aov(results~tests), ordered=TRUE)
# medium-non pval>alpha
# heavy-non pval>alpha
# heavy-medium pval>alpha
# light-heavy pval>alpha
#
# There are 2 groups: 
# N,M,H  and  L,H

















