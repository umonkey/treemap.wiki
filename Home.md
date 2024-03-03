Welcome to the treemap wiki!

This is an open source project for mapping urban trees.


## Architecture

This is an API-first application, with backend written in Rust, and frontend written in TypeScript (Vue).  For database, we use SQLite, for processing requests we use Amazon SQS (maybe a local queue implementation, also based on SQLite?).