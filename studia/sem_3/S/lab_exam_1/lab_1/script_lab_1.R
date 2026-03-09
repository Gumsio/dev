#1

data = read.csv("flights.csv", sep=";")
class(data)

colors = c("red", "orange", 'yellow', 'green', 'blue', 'purple')
par( mfrow = c(2,3) )
for (year in 1:6){
  title = paste("Passengers from", substr(names(data)[year], 2, 5))
  hist(data[,year], main=title, xlab="ID", ylab="number of flights", , col=colors[year])
}


#2
install.packages("arm")

data = read.csv("notes.csv", sep=";", dec=",")
class(data)

par( mfrow = c(2,2) )
for (group in 1:4){
  grades = na.omit(data[,group])
  title = paste("Grades from group", substr(names(data)[group], 7, 8))
  discrete.histogram(grades, main=title)
}

par( mfrow = c(2,2) )
for (group in 1:4){
  grades = na.omit(data[,group])
  ftab = table(grades)
  title = paste("Grades from group", substr(names(data)[group], 7, 8))
  pie(ftab, main=title)
}


#3

data = read.csv("strawberries.csv", sep=";")
class(data)

par( mfrow = c(1, 2) )
for (year in 1:2){
  title = substr(names(data)[year], 6, 10)
  hist(na.omit(data[, year]), freq=F, main=title, xlab="number of crops", ylab="probability")
}

probs = na.omit(data[, 1])
ftab = table(cut(probs, seq(80, 140, 10)))
pie(ftab)


#1.2

data = read.csv("flights.csv", sep=";")
class(data)

for (year in 1:6){
  dat = data[, year]
  mu = round(mean(dat), 2)
  med = median(dat)
  sigma = sd(dat)
  first_quartile = quantile(dat, probs=c(0.25))
  third_quartile = quantile(dat, probs=c(0.75))
  var_idx = sigma/mu * 100
  
  print("")
  print(paste("YEAR", substr(names(data)[year], 2, 5)))
  print(paste("mean number of passengers", "is", mu))
  print(paste("median of passengers", "is", med))      
  print(paste("standard deviation of passengers", "is", sigma))  
  print(paste("first quartile of passengers", "is", first_quartile))
  print(paste("second quartile of passengers", "is", med))  
  print(paste("third quartile of passengers", "is", third_quartile))  
  print(paste("variability index of passengers", "is", var_idx))  
}

boxplot(data)


#2.2

data = read.csv("notes.csv", sep=";", dec=",")
class(data)

boxplot(data)


#3.2

data = read.csv("strawberries.csv", sep=";")
class(data)

boxplot(data)

ftab = table(cut(na.omit(data[, 1]), seq(80, 140, 10)))
pie(ftab)











