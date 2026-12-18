# Practical 2 — Hadoop and HDFS notes

The uploaded assignment objective includes installing, configuring and running Hadoop/HDFS. The correct installation steps depend on the lab operating system, Java version, Hadoop version, and permissions. This file records common HDFS commands; it is not a substitute for your college's specific configuration sheet.

## Common HDFS commands

```bash
hadoop version
start-dfs.sh
hdfs dfs -mkdir -p /user/<username>/input
hdfs dfs -put sample.txt /user/<username>/input/
hdfs dfs -ls /user/<username>/input
hdfs dfs -cat /user/<username>/input/sample.txt
hdfs dfs -get /user/<username>/input/sample.txt .
hdfs dfs -rm /user/<username>/input/sample.txt
stop-dfs.sh
```

Replace `<username>` with the configured HDFS user. Do not start/stop services on a shared computer without permission.

## Example user-defined package structure

```text
student_package/
    __init__.py
    student.py
main.py
```

`student_package/student.py`:

```python
class Student:
    def __init__(self, name):
        self.name = name

    def display(self):
        return f"Student name: {self.name}"
```

`student_package/__init__.py`:

```python
from .student import Student
```

`main.py`:

```python
from student_package import Student

student = Student("Amit")
print(student.display())
```
