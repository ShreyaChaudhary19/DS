# Practical 2 — Hadoop and HDFS

The Assignment-02 objective also includes installing, configuring and running Hadoop and HDFS.

The uploaded six-page handout states this objective but does not specify an operating system, Java version, Hadoop version, configuration-file values, or installation commands. Use your college's prescribed setup instructions for those environment-specific steps.

## Common HDFS commands after Hadoop is configured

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

Replace `<username>` with the HDFS username configured in your lab. Service start/stop commands and paths can differ by operating system and Hadoop installation. Do not run them on a shared lab computer unless you are authorized to do so.
