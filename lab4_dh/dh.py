import secrets

PRIMES = (167, 227, 263, 347, 383, 467)


def generate(count):
    p = secrets.choice(PRIMES)
    g = secrets.choice([x for x in range(2, p-1)
                        if pow(x, (p-1)//2, p) != 1])
    users = []
    for _ in range(count):
        secret = secrets.randbelow(p-4) + 2
        if secret >= (p-1)//2:
            secret += 1
        users.append((secret, pow(g, secret, p)))
    return p, g, users


def exchange(p, g, users, i, j):
    if not (1 <= i <= len(users) and 1 <= j <= len(users) and i != j):
        raise ValueError('Choose two different IDs from the table')
    a, A = users[i-1]
    b, B = users[j-1]
    print(f'User {i} sends to user {j}: A = {g}^{a} mod {p} = {A}')
    print(f'User {j} sends to user {i}: B = {g}^{b} mod {p} = {B}')
    left = pow(B, a, p)
    right = pow(A, b, p)
    print(f'User {i}: B^a mod p = {B}^{a} mod {p} = {left}')
    print(f'User {j}: A^b mod p = {A}^{b} mod {p} = {right}')
    if left != right:
        raise ArithmeticError('Keys do not match')
    print('Shared secret key:', left)
    return left


def main():
    while True:
        try:
            n = int(input('Number of users (0 to exit): '))
            if n == 0:
                return
            if n >= 2:
                break
        except ValueError:
            pass
        print('Enter an integer of at least 2')
    p, g, users = generate(n)
    print('   ID     p     g      Private x      Public g^x mod p')
    for i, (x, y) in enumerate(users, 1):
        print(f'{i:5}{p:6}{g:6}{x:15}{y:22}')
    while True:
        pair = input('\nTwo space-separated user IDs (0 to exit): ').strip()
        if pair == '0':
            break
        try:
            i, j = map(int, pair.split())
            exchange(p, g, users, i, j)
        except ValueError:
            print('Enter two different IDs from the table')


if __name__ == '__main__':
    main()
