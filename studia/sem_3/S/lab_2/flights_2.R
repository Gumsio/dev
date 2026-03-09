data = read.csv("flights.csv", sep=";")

class(data)

cols = c("red", "orange", "yellow", "green", "blue", "purple")

par( mfrow= c(2,3) )
for (year in 1:6){
  title = paste("Passengers from", substr(names(data)[year], 2, 5))
  hist(data[,year], main = title, xlab="ID", ylab = "count", col = cols[year])
}
