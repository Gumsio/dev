setwd("C:\\Users\\jgumi\\OneDrive\\Pulpit\\local\\programy_studia\\sem_3\\S\\lab_2")
data = read.csv("flights.csv", sep=";")
data

#dimensions
dim(data)

#only first column
data$X1955

br = seq(225,375,25)
title = paste("Passengers from", substr(names(data)[1], 2, 5))


hist(data$X1955, breaks = br, main = title, xlab = "ID", ylab = "Count")

cols = c("red", "orange", "yellow", "green", "blue", "purple")

par( mfrow= c(2,3) )
for (year in 1:6){
  title = paste("Passengers from", substr(names(data)[year], 2, 5))
  hist(data[,year], main = title, xlab = "ID", ylab = "Count", col = cols[year])
}
