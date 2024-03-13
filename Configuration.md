This section describes how to configure components.

## Backend

### TREEMAP_WORKERS

This environment variable controls how many worker threads will be running.  For development purpose, one thread is enough.  For production environment, it is recommended to run as many as you have CPU cores.  It makes sense to run a few times more workers in case there are blocking tasks inside requests (we'll need to measure this).