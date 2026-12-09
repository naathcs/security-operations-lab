import csv

# ========= CODE =========

with open('/Users/naathcs/Documents/Codes/30-day-plan/security_operations_30_day_lab/data/security_events.csv', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)
        break

# ========= ANSWER BELOWS THIS LINE =========
# Item 01
with open('/Users/naathcs/Documents/Codes/30-day-plan/security_operations_30_day_lab/data/security_events.csv', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row.get('event_time'))
        print(row.get('event_type'))
        print(row.get('username'))
        print(row.get('source_ip'))
        break

# Item 02
with open('/Users/naathcs/Documents/Codes/30-day-plan/security_operations_30_day_lab/data/security_events.csv', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    count = 0
    for row in reader:
        count += 1
        print(f'{count}: {row.get('event_type')}')
    print(f'Total Rows: {count}')

# Item 03
with open('/Users/naathcs/Documents/Codes/30-day-plan/security_operations_30_day_lab/data/security_events.csv', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)
    count = 0
    lows = 0
    mediums =0
    highs =0
    others =0
    hosts = set()
    users = set()
    for row in reader:
        count+=1
        hosts.add(row['host'])
        users.add(row['username'])
        if row['severity'] == 'low':
            lows+=1
        elif row['severity'] == 'medium':
            mediums+=1
        elif row['severity'] == 'high':
            highs+=1
        else:
            others+=1

    print(f'Event count: {count}')
    print(f'Unique hosts: {len(hosts)}')
    print(f'Unique users: {len(users)}')
    print(f'Severity Count\nLow: {lows}\nMedium: {mediums}\nHigh: {highs}\nOther: {others}')

# Item 04
def hostname_search():
    with open('/Users/naathcs/Documents/Codes/30-day-plan/security_operations_30_day_lab/data/security_events.csv', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)

        hostname = input('Enter a hostname to search: ')

        for row in reader:
            if row['host'] == hostname:
                print(f'Host Info:\n {row}')
                break
            else:
                print('No host found!')
                break

hostname_search()