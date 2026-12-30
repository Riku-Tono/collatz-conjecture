"""Integer disk arithmetic and a certificate for the root near 53."""
from fractions import Fraction as Fr
from math import factorial, isqrt

Q = 1 << 176
B = 4096


def ceil(n, d):
    return (n + d - 1)//d


class Ball:
    """A complex disk centered at (x+iy)/Q, of radius e/Q."""
    __slots__ = ("x", "y", "e")

    def __init__(self, x=0, y=0, e=0):
        self.x, self.y, self.e = x, y, e

    def inflate(self, e):
        return Ball(self.x, self.y, self.e + e)

    def __add__(self, w):
        return Ball(self.x + w.x, self.y + w.y, self.e + w.e)

    def __neg__(self):
        return Ball(-self.x, -self.y, self.e)

    def __sub__(self, w):
        return self + (-w)

    def __mul__(self, w):
        if isinstance(w, int):
            return Ball(self.x*w, self.y*w, self.e*abs(w))
        # Bound the two linear terms and product of radii. Rounding the
        # two coordinates costs less than two additional units.
        t = (abs(self.x) + abs(self.y) + self.e)*w.e + (abs(w.x) + abs(w.y))*self.e
        return Ball((self.x*w.x - self.y*w.y)//Q,
                    (self.x*w.y + self.y*w.x)//Q, ceil(t, Q) + 2)

    def __truediv__(self, d):
        assert isinstance(d, int) and d > 0
        return Ball(self.x//d, self.y//d, ceil(self.e, d) + 2)

    def upper(self):
        return isqrt(self.x*self.x + self.y*self.y) + 1 + self.e

    def lower(self):
        return max(0, isqrt(self.x*self.x + self.y*self.y) - self.e)

    def approx(self):
        return complex(self.x/Q, self.y/Q)


one = Ball(Q)


def log_ratio(n, d):
    """log(n/d) from twice the atanh series for (n-d)/(n+d)."""
    assert 0 < d <= n <= 2*d
    p, q = n - d, n + d
    a, b = p, q
    total = 0
    for j in range(60):
        total += (2*Q*a)//((2*j+1)*b)
        a *= p*p
        b *= q*q
    # Truncating each term costs <1 unit. Tail <= 2*(1/3)^121/(121*(1-1/9)).
    assert 18*Q < 121*8*3**121
    return Ball(total, 0, 61)


def exp(w):
    x = w/1024
    assert x.upper() < Q
    y = one
    for i in range(48, 0, -1):
        y = one + y*x/i
    assert 3*Q < factorial(49)
    y = y.inflate(1)
    for _ in range(10):
        y = y*y
    return y


L = log_ratio(2, 1)
H = log_ratio(3, 2)


def get_root():
    # The center z0 is exactly this dyadic complex number.
    r = Fr("0.9930258933822917782048509192138684136135938167")
    i = Fr("480.494773145747806454967161614862954931226419759")
    z0 = Ball(int(Q*r), int(Q*i))
    radius = ceil(Q, 10**28)
    z = z0.inflate(radius)
    assert 993*Q < 1000*(z.x-z.e) and z.x+z.e < Q and z.upper() < 481*Q
    a0, b0 = exp(-z0*L), exp(z0*H)/3
    f0 = a0 + b0 - one
    d0 = a0*L - b0*H
    # For 0 < Re z < 1, |f''| < 2. Compare f to its linear term on this circle.
    assert Q*f0.upper() + radius**2 < d0.lower()*radius
    a, b = exp(-z*L), exp(z*H)/3
    d = a*L - b*H
    assert d.lower()*1000 > 148*Q
    print("z, |d|", z.approx(), abs(d.approx()), flush=True)
    return z, a, b, d
