import argparse
import sys
from math import isqrt


def prime(p):
    if p < 2 or any(p % k == 0 for k in range(2, isqrt(p)+1)):
        raise ValueError("p must be prime")


class Curve:
    def __init__(self, p, a, b):
        prime(p)
        if p <= 3 or (4*a**3 + 27*b**2) % p == 0:
            raise ValueError("The curve must be nonsingular and p must be greater than 3")
        self.p, self.a, self.b = p, a, b

    def contains(self, x, y):
        return (y*y - x**3 - self.a*x - self.b) % self.p == 0

    def points(self):
        return [None] + [(x,y) for x in range(self.p)
                         for y in range(self.p) if self.contains(x,y)]

    def add(self, left, right):
        if left is None:
            return right
        if right is None:
            return left
        p = self.p
        x, y = left
        u, v = right
        if x == u and (y+v) % p == 0:
            return None
        if left == right:
            slope = (3*x*x+self.a)*pow(2*y, -1, p) % p
        else:
            slope = (v-y)*pow(u-x, -1, p) % p
        r = (slope*slope-x-u) % p
        return r, (slope*(x-r)-y) % p

    def multiply(self, x, y, m, trace=False):
        if not self.contains(x,y):
            raise ValueError("Point is not on the curve")
        point = x % self.p, (-y if m < 0 else y) % self.p
        total = None
        if trace:
            print("    2^i   bit       point         sum")
        for i, bit in enumerate(reversed(bin(abs(m))[2:])):
            if bit == "1":
                total = self.add(total, point)
            if trace:
                print(f"{2**i:7} {bit:>5} {label(point):>11} {label(total):>11}")
            point = self.add(point, point)
        return total


def label(x):
    return "O" if x is None else str(x).replace(" ", "")


def table(group, op, symbol, orders):
    n = len(group)
    width = max(len(str(n))+2, max(map(len,map(label,group)))+1)

    def row(head, cells, tail=""):
        print(head.rjust(width), "|", "".join(c.rjust(width) for c in cells), tail)

    if not orders:
        row(symbol, map(label, group))
        for x in group:
            row(label(x), (label(op(x,y)) for y in group))
        return
    row("g", [f"g^{i}" if symbol=="*" else f"{i}g" for i in range(1,n+1)], "| ord")
    generators = []
    for x in group:
        values = []
        current = group[0]
        for i in range(n):
            current = op(current,x)
            values.append(current)
        order = values.index(group[0])+1
        if order == n:
            generators.append(label(x))
        row(label(x), map(label,values), f"| {order}" + (" *" if order==n else ""))
    print("Generators:", ", ".join(generators) or "none")


def run(argv):
    parser = argparse.ArgumentParser(description="Group tables and scalar multiplication")
    parser.add_argument("task", type=int, choices=range(1,6))
    parser.add_argument("numbers", nargs="+", type=int, help="p [a b [x y m]]")
    args = parser.parse_args(argv)
    task, nums = args.task, args.numbers
    if len(nums) != [1,1,6,3,3][task-1]:
        parser.error("1,2: p   3: p a b x y m   4,5: p a b")
    try:
        p = nums[0]
        if task <= 2:
            prime(p)
            table(range(1,p), lambda x,y: x*y%p, "*", task==2)
        else:
            curve = Curve(*nums[:3])
            if task == 3:
                print("Result:", label(curve.multiply(*nums[3:], trace=True)))
            else:
                table(curve.points(), curve.add, "+", task==5)
    except ValueError as error:
        parser.error(str(error))


def main():
    if len(sys.argv) > 1:
        run(sys.argv[1:])
        return
    examples = ['7', '7', '53 45 27 6 47 120', '7 1 3', '7 1 3']
    while True:
        print("""
1. Multiplication modulo p
2. Orders of residues
3. Scalar multiplication
4. Point addition
5. Point orders
6. Run all demos
0. Exit""")
        choice = input('Choose an option: ')
        if choice == '0':
            return
        if choice == '6':
            for i, data in enumerate(examples, 1):
                print(f'Task {i}, parameters {data}')
                run([str(i)] + data.split())
        elif choice in ('1', '2', '3', '4', '5'):
            names = ['p', 'p', 'p a b x y m', 'p a b', 'p a b'][int(choice)-1]
            data = input(f'{names} [Enter = {examples[int(choice)-1]}]: ')
            try:
                run([choice] + (data or examples[int(choice)-1]).split())
            except SystemExit:
                continue
        else:
            print('Invalid option')


if __name__ == '__main__':
    main()
