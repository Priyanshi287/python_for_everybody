#NORMAL DISTRIBUTION(GAUSSIAN)
#It fits the probability distribution of many events, eg. IQ Scores, Heartbeat etc.
#random.normal() method to get a Normal Data Distribution.
"""It has three parameters:
loc - (Mean) where the peak of the bell exists.
scale - (Standard Deviation) how flat the graph distribution should be.
size - The shape of the returned array"""

from numpy import random
x=random.normal(loc=1, scale =2, size=(2,3))#loc means mean will be around 1; scale means standard deviation ; size is 2 rows and 3 col
print(x)

#BINOMIAL DISTRIBUTION

#has 3 parameter; n=no of trials; p =probablity of occurence; size=shape of returned array
from numpy import random
import matplotlib.pyplot as plt
import seaborn as sns
sns.displot(random.binomial(n=10, p=0.5, size=10000))
plt.show() 
data={
    "normal":random.normal(loc=50, scale=5, size=1000),
    "binomial":random.binomial(n=100, p=0.5, size=1000)
}
sns.displot(data, kind="kde")
plt.show()

#POISSON DISTRIBUTION
#It estimates how many times an event can happen in a specified time.
#2 parameters=> lam - rate or known number of occurrences;size: shape of returned array

sns.displot(random.poisson(lam=2, size=1000))
plt.show()

#UNIFORM DISTRIBUTION-Used to describe probability where every event has equal chances of occuring.E.g. Generation of random numbers.

"""
low- lower bound -default 0.0
high- upper bound-default 1.0
size- shape

"""
x=random.uniform(size=(2,3))
print(x)

#logistic distribution-describe growth.
"""
loc - mean, where the peak is. Default 0.
scale - standard deviation, the flatness of distribution. Default 1.
size - The shape of the returned array."""

#MULTINOMIAL DISTRIBUTION-It describes outcomes of multi-nomial scenarios unlike binomial where scenarios must be only one of two. e.g. Blood type of a population, dice roll outcome.
"""
n - number of times to run the experiment.
pvals - list of probabilties of outcomes (e.g. [1/6, 1/6, 1/6, 1/6, 1/6, 1/6] for dice roll).
size - The shape of the returned array."""
b=random.multinomial(n=6, pvals[1/6,1/6,1/6])
print(b)

#EXPONENTIAL DISTRIBUTION:describes time till next event 
"""
scale - inverse of rate ( see lam in poisson distribution ) defaults to 1.0. 
size - The shape of the returned arrayPoisson distribution deals with number of occurences of an event in a time period whereas exponential distribution deals with the time between these events."""

#Chi Square Distribution=
"""It has two parameters:df - (degree of freedom).
size - The shape of the returned array. """

"""Rayleigh Distribution
Rayleigh distribution is used in signal processing.

It has two parameters:

scale - (standard deviation) decides how flat the distribution will be default 1.0).

size - The shape of the returned array."""

"""Pareto Distribution
A distribution following Pareto's law i.e. 80-20 distribution (20% factors cause 80% outcome).

It has two parameter:

a - shape parameter.

size - The shape of the returned array."""