library(arm)

data = read.csv("notes.csv", sep=";", dec=",")

data

table(na.omit(data))

for (i in 1:4){
  table(na.omit(data[,i]))
}

par( mfrow=c(2,2) )
for (i in 1:4){
  discrete.histogram(na.omit(data[,i]))
}
