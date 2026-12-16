# ========== CODE ==========
def is_failed_login(row):
    return row.get('event_type') == 'login_failed'
print(is_failed_login({'event_type': 'login_failed'}))
print(is_failed_login({'event_type':'login_success'}))
print(is_failed_login({}))

# ========== ANSWER BELOW ==========
### Practice 02
# Item 01
def is_auth_event(row):
    return row.get('event_type') == 'login_failed' or row.get('event_type') == 'login_success'

print(is_auth_event({'event_type': 'login_failed'})) # True
print(is_auth_event({'event_type': 'login_success'})) # True
print(is_auth_event({})) # False

# Item 02
import csv

with open('../data/security_events.csv', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)

    def is_auth_event(row):
        if row.get('event_type') == 'AUTH':
            return row.get('action') == 'SUCCESS' or row.get('action') == 'FAILURE'
        else:
            return False

    for row in reader:
        print(is_auth_event(row))
    print(is_auth_event({}))

### Practice 03
import csv

def load_events(path):
    with open(path, newline='', encoding='utf-8') as file:
        return list(csv.DictReader(file))

events = load_events('../data/security_events.csv')
print('Loaded: ', len(events))
print('First Record: ', events[0])

# Item 01
counter = 0
while counter < 3:
    print(f'Record: ', events[counter])
    counter+=1

# Item 02
print('Columns: ', events[0].keys())

### Practice 04
failed = [row for row in events if row.get('action') == 'FAILURE']
print('Failed login events: ', len(failed))

counts_by_user = {}
for row in failed:
    user = row.get('username') or 'unknow'
    counts_by_user[user] = counts_by_user.get(user, 0) + 1
    print(counts_by_user)

# Item 01
count_user = {}
for row in failed:
    username = row['username']
    count_user[username] = 0

with open('../data/security_events.csv', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)

    for row in reader:
        username = row['username'] or 'unknown'
        
        if row['action'] == 'FAILURE':
            count_user[username] += 1

    print('Status Failure count: \n', count_user)

# Item 02
ipCount = {}
for row in failed:
    ipAddress = row['source_ip']
    ipCount[ipAddress] = 0

with open('../data/security_events.csv', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)

    for row in reader:
        ipAddress = row['source_ip'] or 'unknown'
        
        if row['action'] == 'FAILURE':
            ipCount[ipAddress] += 1

    print('Status Failure count: \n', ipCount)

# Item 03
ipCount = {}
for row in failed:
    ipAddress = row['source_ip']
    ipCount[ipAddress] = 0

with open('../data/security_events.csv', newline='', encoding='utf-8') as file:
    reader = csv.DictReader(file)

    for row in reader:
        ipAddress = row['source_ip'] or 'unknown'
        
        if row['action'] == 'FAILURE':
            ipCount[ipAddress] += 1

    print('Status Failure count: \n', ipCount)

descIPCount = sorted(ipCount, key=lambda x: x[0], reverse=True)
print('High failure count\nIP: ', descIPCount[0], f'\nThere are {next(iter(ipCount.values()))} failures')