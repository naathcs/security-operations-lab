# Lab Log

## Day 01 - Python and SOC Data

Python foundations through SOC Data.

### Objectives

- Run Python
- Practice variables, types, lists, dictionaries, conditions, and loops.
- Read CSV log data using `csv.DictReader`
- Count failed logins and write an evidence-based observation.

**Python version:** 3.13.7

## Practice 01 

Practice python warm-up with variables and types.

1. Change alert_count to 7. Predict the result of alert_count + 3 before running it.
2. Try adding a string to an integer; observe the *TypeError*. Explain why.
3. Use `str(alert_count)` to convert the number for string concatenation.

The answers and results for practice 01 can be found in the `day_01_python_exercises.py` under section 01 starts at line 2.

## Practice 02

Using lists and dictionarioes representing events.

1. Add a host key with value LAPTOP-01 and print it.
2. Try `event['missing_field']`; compare the *KeyError* with `event.get('missing_field')`.
3. Explain why `.get()` is useful when log records might not contain every field.


### Answer

2. The  `event.get()` will check the dictionary or list and, for the requested key and return it. In case there isn't a key match, the result is `None`. While the `event[]` will generate a *KeyError* because it is trying to access a key with that value but since it does not exist, it will generate an error and crash the program.

![event[] KeyError](event_keyError.png)

3. The `.get()` method is a safe way to check for keys in a dictionary without generating an error and crashing the program in the process. The method allows it to ask for a key and a value for that key (*i.e. get(key, value)*).

## Practice 03

Loops and Conditions.

1. Try attempts values 2, 3 and 6; change the threshold to 3. >= includes the threshold itself.

### Answer

1. The new attempts were made under the new threshold. A function was created to run the new attempts and achieve all the results in the same run.

![alt text](thresholds.png)

## Practice 04 

Read the `security_events` file with the `csv.DictReader`.

1. Use the *for loop* to get timestamp, event type, username, and source IP.
2. Print only *event type* for every row. Add a count to the rows. Watch out for iterators consumption.
3. Print the count, unique hosts, unique users and severity counts
4. Add a CLI prompt to search by hostnames.

### Answer

File  `src/day1_csv_practice.py`

1. Inside the `open()` function used to read the csv file with the `DictReader`, there is a *for loop* that check for each row and print the first line of each requested column.
2. Using the open function and the `DictReader` a *for loop* is used to check each row, increment the counter for the rows, and print the event type. At the end, the total row count is also printed and the number should match the last event print.
3. A couple of variables were created for the counts, a *for loop* that will check each row for the host and the username and it prints the count for each one. After, there is an *if statement* to count the amount of each severity level. After all the checks, it prints the count for unique hosts and users, and the severity count. 
4. A function for a hostname search. It asks for the user to input a host, the function checks if the input matches any of the rows in the dictionary, then it returns the row in question. In case no match is found a message let's the user know about it.

## Practice 05

Create a file to check failed logins. The practice is intended to notice the fails and examine them.

1. Add a counter for `login success`.
2. Print the counts for successes and fails and their totals (authentication events).
3. Count failed logins by username using a dictionary. Initialize a username's count if it is not present, then increment it.

### Answer

File  `src/day1_failed_logins.py`
1. Adding an *if statement* to an existing code that already checks for failure. The new addition is checking for sucesses.
2. Another *if statement* is added to count the total authentication events. then three prints are following to display the total authentication events, and from this total, how many were a `FAILURE` and how many were a `SUCCESS`.
3. This item call the file to check for the usernames and create a dictionary with the values and a zero value assigned to each username. A new script is started because of iterator consumption, the a *for loop* to call the username from the file. Still inside the loop, an *if statement* is started to check the actions in each row, in case of `FAILURE` the **zero** that was added in the dictionary, is incremented to the username that the loop checked in that row. The action will reapeat itself for every row of the file. Once every row is checked, the code exit the `open()` function with the script and a new *for loop* is started to check each username and failure in the created dictionary. The output of the loop is below.

```
User: ana.ribeiro | Failures: 7
User: fabio.alves | Failures: 0
User: giovana.martins | Failures: 5
User: bruno.costa | Failures: 0
User: elisa.rocha | Failures: 2
```

## Final Thoughts

Being the first day of actual exercises focusing on Python foundations and simple security logs, it was interesting to learn and start to understand this side of the language and the security role in the IT field, and how important it is to have a professional to work securing the logs. 

The goal is to understand the role of a Junior SOC Analyst through daily practice and using tools I am familiar with along with learning new tools used daily in the role and field. Pythong is a strong start to create small pieces of code that helps the analyst to filter the events, users, actions and severities and direction to the correct department and/or take the necessary action towards it.


## References

- [Python tutorial: basic expressions/types](https://docs.python.org/3/tutorial/introduction.html)
- [Python control flow (if, for)](https://docs.python.org/3/tutorial/controlflow.html)
- [Python data structures (lists/dictionaries)](https://docs.python.org/3/tutorial/datastructures.html)
- [CSV module / DictReader](https://docs.python.org/3/library/csv.html)
- [OWASP Logging Cheat Sheet](://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)