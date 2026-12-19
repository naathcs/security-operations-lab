# ========== CODE ==========
import csv

path = './data/security_events.csv' # Item 04
total = failed = success = 0
failed_by_user = {}
try:
    with open(path, newline='', encoding='utf-8') as file:
        for row in  csv.DictReader(file):
            total += 1
            kind = row.get('action', '')

            if kind == 'FAILURE':
                failed += 1
                user = row.get('username') or 'unknown'
                failed_by_user[user] = failed_by_user.get(user, 0) + 1
            elif kind == 'SUCCESS':
                success += 1

        print('=== Synthetic Event Summary ===')
        print('Total events: ', total)
        print('Failed logins: ', failed)
        print('Successful logins: ', success)
        print('Failed logins by user:')
        for user, count in sorted(failed_by_user.items()):
            print(f'{user}: {count}')

    # ========== ANSWERS ==========
    # Item 01
    total = auth = process = dns = network = other = 0
    auth_process = {}

    with open(path, newline='', encoding='utf-8') as file:
        for row in  csv.DictReader(file):
            total += 1
            kind = row.get('event_type', '')

            if kind == 'AUTH':
                auth += 1
                event = row.get('event_type') or 'unknown'
                user = row.get('username') or 'unknown'
                auth_process[user] = auth_process.get(user, 0) + 1
            elif kind == 'PROCESS':
                process += 1
            elif kind == 'DNS':
                dns += 1
            elif kind == 'NETWORK':
                network += 1
            else:
                other += 1

        print('\n=== Synthetic Event Summary ===')
        print('Total events: ', total)
        print('Authentications: ', auth)
        print('Processes: ', process)
        print('DNS processes: ', dns)
        print('Network processes: ', network)
        print('Unknown processes: ', other)
        print('\nTotal Authentication by User:')
        for user, count in sorted(auth_process.items()):
            print(f'{user}: {count}')

    # Item 02
    total = failed = success = 0
    failed_by_IP = {}

    with open(path, newline='', encoding='utf-8') as file:
        for row in  csv.DictReader(file):
            total += 1
            kind = row.get('action', '')

            if kind == 'FAILURE':
                failed += 1
                IPAddress = row.get('source_ip') or 'unknown'
                failed_by_IP[IPAddress] = failed_by_IP.get(IPAddress, 0) + 1
            elif kind == 'SUCCESS':
                success += 1

        if failed == 0: # Item 03
            print('No failed login events found.')
        else:
            print('\nFailed logins by IP Address:')
            for IPAddress, count in sorted(failed_by_IP.items(), key=lambda c: c[1], reverse=True):
                print(f'{IPAddress}: {count}')
except FileNotFoundError: # Optional Item 
    print('** Something  wrong with the file. **\n** Check the file path. ** ')