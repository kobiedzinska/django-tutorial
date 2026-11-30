def post_fork(server, worker):
    from mysite.telemetry import setup_telemetry

    setup_telemetry()