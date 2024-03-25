This section describes how to configure components.

**Table of Contents:**

- [Backend](#backend)
  - [SQLITE_PATH](#sqlite_path)
  - [TREEMAP_WORKERS](#treemap_workers)


## Backend

### SQLITE_PATH

When using the [SQLite](https://www.sqlite.org/) backend, you need to specify the name of the database to use.  This variable does just that.  The value is the file path, relative or absolute.  Example:

```
$ SQLITE_PATH=./database.sqlite ./treemap
```

Or, you can put the path in your `.env` file, see [this example](https://github.com/umonkey/treemap/blob/master/backend/.env.dist).

To create the database, use the provided schema file, like this:

```
$ sqlite3 ./database.sqlite < dev/schema-sqlite.sql
```


### TREEMAP_WORKERS

This environment variable controls how many worker threads will be running.  For development purpose, one thread is enough.  For production environment, it is recommended to run as many as you have CPU cores.  It makes sense to run a few times more workers in case there are blocking tasks inside requests (we'll need to measure this).