# when initializing Docker container by "docker-compose up --build"

- failed to solve: Internal: stream terminated by RST_STREAM with error code: INTERNAL_ERROR
    * solved by changing the encoding indicator in the status bar in Dockerfile to UTF-8.


