"""Independent mathematical checks. Requires SciPy. Reads no files or catalogue rows."""
from math import sqrt, log, ceil
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.stats import beta, norm

se = .0924  # reported fit-only GLS SE, treated as known for this comparison
M = 100
def power(b):
    # Direct known-template slope test, absolute standardized fit coefficient.
    # Given |Z|=t, all M independent standard-normal nulls lose with prob (2 Phi(t)-1)^M.
    delta = b/se
    def integrand(t):
        return (norm.pdf(t-delta)+norm.pdf(t+delta))*(2*norm.cdf(t)-1)**M
    return quad(integrand,0,20,epsabs=1e-12)[0]

assert abs(power(0)-1/101)<1e-10
for b in [0,.05,.27,.45]:
    print('slope, idealized direct rank power',b,power(b))
print('direct rank beta80',brentq(lambda b: power(b)-.8,0,.5))
for k in [23,24,25]:
    print('one-sided 95% lower',k,'of 25', beta.ppf(.05,k,26-k))
print('one-sided 95% upper 0/10',1-.05**.1)
print('n for zero events to give upper <=.05 and <=.01',[ceil(log(.05)/log(1-q)) for q in [.05,.01]])
print('Binomial probability of zero calls in 10 at nominal rank size',(100/101)**10)
print('residualized fraction squared, implied absolute correlation',.0216**2,sqrt(1-.0216**2))
print('split, free, implied extra rank, frozen fraction',806+660,125,806-660-125,1-125/806)
print('anchor ratio',10**(.176/5))
