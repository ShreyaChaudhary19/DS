# Practical 2 — Hadoop and HDFS command notes

The Assignment-02 objective also mentions installing, configuring and running Hadoop/HDFS. The uploaded handout does not provide a specific operating-system version, Java version, Hadoop version, or configuration-file values, so those installation settings must come from your college lab instructions.

## Common commands used after Hadoop is configured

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

Replace `<username>` with the configured HDFS user. Run service start/stop commands only in an environment where you have permission. On Windows or a preconfigured college lab, the available command names may differ.
