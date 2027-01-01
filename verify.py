#!/usr/bin/env python3
"""Verify the periodic orbit in orbit.json with a DOP853 integrator."""
import json, numpy as np
from scipy.integrate import solve_ivp

def rhs(t, y, m):
    r = y[:9].reshape(3,3); v = y[9:].reshape(3,3)
    a = np.zeros((3,3))
    for i in range(3):
        for j in range(3):
            if i == j: continue
            d = r[j] - r[i]
            a[i] += m[j]*d/np.dot(d,d)**1.5
    return np.concatenate([v.ravel(), a.ravel()])

def main():
    d = json.load(open('orbit.json'))
    m = np.array([1.0, 1.0, 1.1])
    r = np.array(d['positions'], float); v = np.array(d['velocities'], float)
    y0 = np.concatenate([r.ravel(), v.ravel()])
    T = d['period']

    sol = solve_ivp(lambda t,y: rhs(t,y,m), (0,T), y0, method='DOP853', rtol=1e-13, atol=1e-15, dense_output=True)
    res = np.max(np.abs(sol.y[:,-1] - y0))
    print('period T = %.15g' % T)
    print('max |state(T) - state(0)| = %.3e' % res)

    ts = np.linspace(0, T, 20001)
    Y = sol.sol(ts)
    md = min(np.linalg.norm(Y[3*i:3*i+3,k] - Y[3*j:3*j+3,k])
             for k in range(len(ts)) for i in range(3) for j in range(i+1,3))
    print('min separation along orbit = %.4g' % md)
    E = 0.5*sum(m[i]*v[i]@v[i] for i in range(3)) - sum(m[i]*m[j]/np.linalg.norm(r[i]-r[j]) for i in range(3) for j in range(i+1,3))
    L = sum(m[i]*np.cross(r[i],v[i]) for i in range(3))
    print('E = %.15g  L = %s' % (E, L))
    assert res < 1e-9 and md > 1e-3
if __name__ == '__main__':
    main()
