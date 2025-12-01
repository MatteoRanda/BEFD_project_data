library(readxl)
library(MASS)
library(ggplot2)
library(fpp2)
library(forecast) 


df = read_excel('dati_stacked.xlsx')
df = df[, 2:4]
df

#the revenue column is character, we change it in numerical
df$Revenue = as.numeric(df$Revenue)
df

#change of value from NaN (not supported by R) to NA
df[36, ]
df[36, ]$Revenue = NA
df[36, ]




#model the orders
fit_orders <- auto.arima(df[,2])
checkresiduals(fit_orders)

#model the revenues 
fit_revenue <- auto.arima(df$Revenue)
fit_revenue
checkresiduals(fit_revenue)

mean(df$Revenue, na.rm= TRUE)
