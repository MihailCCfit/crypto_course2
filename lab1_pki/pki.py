from collections import deque

NETWORK = {'A': ['B', 'C'], 'B': ['A', 'D'], 'C': ['D', 'Ivan'],
           'D': ['B', 'Anna'], 'E': ['Oleg']}
ISSUER = {'Ivan': 'C', 'Anna': 'D', 'C': 'A', 'D': 'B', 'B': 'A',
          'A': None, 'E': None, 'Oleg': 'E'}


def network_chain(graph, start, target):
    queue = deque([[start]])
    seen = {start}
    while queue:
        path = queue.popleft()
        if path[-1] == target:
            return path
        for node in graph.get(path[-1], []):
            if node not in seen:
                seen.add(node)
                queue.append(path + [node])
    return []


def hierarchy_chain(issuer, start, target):
    path = []
    while target in issuer and target not in path:
        path.append(target)
        if target == start:
            return path[::-1]
        target = issuer[target]
    return []


def show(mode, start, target):
    if start not in NETWORK or target not in ISSUER:
        print('Unknown CA or certificate holder')
        return
    path = (network_chain(NETWORK, start, target) if mode == '1'
            else hierarchy_chain(ISSUER, start, target))
    print(' -> '.join(path) if path else 'No trust chain found')


def main():
    while True:
        print('\n1. Mesh PKI\n2. Hierarchical PKI\n3. Demo\n0. Exit')
        choice = input('Choose an option: ')
        if choice == '0':
            break
        if choice == '3':
            for mode, title in [('1', 'Mesh'), ('2', 'Hierarchical')]:
                print(title, 'PKI, trusted CA A')
                for name in ['Anna', 'Ivan', 'Oleg']:
                    print(name, end=': ')
                    show(mode, 'A', name)
        elif choice in ('1', '2'):
            if choice == '1':
                for ca, nodes in NETWORK.items():
                    print(ca, '->', ', '.join(nodes))
            else:
                for owner, ca in ISSUER.items():
                    print(owner, '<-', ca or 'root')
            show(choice, input('Trusted CA (A-E): ').strip().upper(),
                 input('Certificate holder: ').strip())
        else:
            print('Invalid option')


if __name__ == '__main__':
    main()
