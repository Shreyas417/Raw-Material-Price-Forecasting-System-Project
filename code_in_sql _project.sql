##Raw spices material forecasting

Create database Agmarknet;
use Agmarknet;
select * from agmarknet ;

 #mean
 select avg(Prices) as mean_prices
 from agmarknet ;

 #variance
 select variance(Prices) as variance_prices
 from agmarknet;
 
 # standard deviation
 select stddev(Prices) as stddev_prices
 from agmarknet ;
  
#Max Min
select max(prices) from agmarknet;
select min(prices) from agmarknet;

SELECT
    (
        SUM(POWER(prices - (SELECT AVG(prices) FROM agmarknet), 3)) / 
        (COUNT(*) * POWER((SELECT STDDEV(prices) FROM agmarknet), 3))
    ) AS skewness,
    (
        (SUM(POWER(prices - (SELECT AVG(prices) FROM agmarknet), 4)) / 
        (COUNT(*) * POWER((SELECT STDDEV(prices) FROM agmarknet), 4))) - 3
    ) AS kurtosis
FROM agmarknet;