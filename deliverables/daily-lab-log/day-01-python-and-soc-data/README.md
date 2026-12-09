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

Read the `security_events` filne with the `csv.DictReader`.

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

