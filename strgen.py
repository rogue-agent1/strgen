#!/usr/bin/env python3
"""strgen - Generate random strings, UUIDs, lorem ipsum, test data."""
import argparse, random, string, uuid, sys, hashlib, time, json

LOREM = "Lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt ut labore et dolore magna aliqua Ut enim ad minim veniam quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur Excepteur sint occaecat cupidatat non proident sunt in culpa qui officia deserunt mollit anim id est laborum".split()

FIRST_NAMES = ['James','Mary','John','Patricia','Robert','Jennifer','Michael','Linda','David','Elizabeth']
LAST_NAMES = ['Smith','Johnson','Williams','Brown','Jones','Garcia','Miller','Davis','Rodriguez','Martinez']
DOMAINS = ['gmail.com','yahoo.com','outlook.com','example.com','test.org']

def main():
    p = argparse.ArgumentParser(description='String and data generator')
    sub = p.add_subparsers(dest='cmd')
    
    rnd = sub.add_parser('random', help='Random string')
    rnd.add_argument('-n', '--length', type=int, default=16)
    rnd.add_argument('-c', '--count', type=int, default=1)
    rnd.add_argument('--alpha', action='store_true', help='Letters only')
    rnd.add_argument('--digits', action='store_true', help='Digits only')
    rnd.add_argument('--hex', action='store_true')
    rnd.add_argument('--charset', help='Custom charset')
    
    uid = sub.add_parser('uuid', help='Generate UUIDs')
    uid.add_argument('-c', '--count', type=int, default=1)
    uid.add_argument('-v', '--version', type=int, default=4, choices=[1,4])
    
    lor = sub.add_parser('lorem', help='Lorem ipsum')
    lor.add_argument('-w', '--words', type=int, default=50)
    lor.add_argument('-s', '--sentences', type=int)
    lor.add_argument('-p', '--paragraphs', type=int)
    
    usr = sub.add_parser('users', help='Generate fake users')
    usr.add_argument('-c', '--count', type=int, default=5)
    usr.add_argument('-j', '--json', action='store_true')
    
    seq = sub.add_parser('sequence', help='Generate sequences')
    seq.add_argument('start', type=int)
    seq.add_argument('end', type=int)
    seq.add_argument('--step', type=int, default=1)
    seq.add_argument('--prefix', default='')
    seq.add_argument('--suffix', default='')
    seq.add_argument('--pad', type=int, default=0)
    
    args = p.parse_args()
    if not args.cmd: p.print_help(); return
    
    if args.cmd == 'random':
        if args.charset: chars = args.charset
        elif args.alpha: chars = string.ascii_letters
        elif args.digits: chars = string.digits
        elif args.hex: chars = string.hexdigits[:16]
        else: chars = string.ascii_letters + string.digits
        for _ in range(args.count):
            print(''.join(random.choices(chars, k=args.length)))
    
    elif args.cmd == 'uuid':
        for _ in range(args.count):
            print(uuid.uuid1() if args.version == 1 else uuid.uuid4())
    
    elif args.cmd == 'lorem':
        if args.paragraphs:
            for i in range(args.paragraphs):
                words = [random.choice(LOREM) for _ in range(random.randint(40, 80))]
                words[0] = words[0].capitalize()
                print(' '.join(words) + '.')
                if i < args.paragraphs - 1: print()
        elif args.sentences:
            for _ in range(args.sentences):
                n = random.randint(8, 15)
                words = [random.choice(LOREM) for _ in range(n)]
                words[0] = words[0].capitalize()
                print(' '.join(words) + '.')
        else:
            words = [random.choice(LOREM) for _ in range(args.words)]
            print(' '.join(words))
    
    elif args.cmd == 'users':
        users = []
        for i in range(args.count):
            first, last = random.choice(FIRST_NAMES), random.choice(LAST_NAMES)
            user = {'id': i+1, 'name': f"{first} {last}",
                    'email': f"{first.lower()}.{last.lower()}@{random.choice(DOMAINS)}",
                    'age': random.randint(18, 75)}
            users.append(user)
        if args.json:
            print(json.dumps(users, indent=2))
        else:
            for u in users:
                print(f"  {u['id']:<4} {u['name']:<25} {u['email']:<35} age:{u['age']}")
    
    elif args.cmd == 'sequence':
        for i in range(args.start, args.end + 1, args.step):
            val = str(i).zfill(args.pad) if args.pad else str(i)
            print(f"{args.prefix}{val}{args.suffix}")

if __name__ == '__main__':
    main()
