import hmac
import secrets


def sign(key, message):
    return hmac.digest(key, message.encode('utf-8'), 'sha256')


def verify(key, message, tag):
    return hmac.compare_digest(sign(key, message), tag)


def transmit(key, message, received):
    tag = sign(key, message)
    print('Sent:', message)
    print('HMAC:', tag.hex())
    print('Received:', received)
    print('Verification:', 'message accepted' if verify(key, received, tag)
          else 'authentication failed, message rejected')


def main():
    key = secrets.token_bytes(32)
    while True:
        print('\n1. Send a message\n2. Modify a message in transit\n3. Demo\n0. Exit')
        choice = input('Choose an option: ')
        if choice == '0':
            break
        if choice == '3':
            message = 'Meeting at 15:00'
            transmit(key, message, message)
            transmit(key, message, 'Meeting at 16:00')
        elif choice in ('1', '2'):
            message = input('Original message: ')
            received = message if choice == '1' else input('Modified message: ')
            transmit(key, message, received)
        else:
            print('Invalid option')


if __name__ == '__main__':
    main()
