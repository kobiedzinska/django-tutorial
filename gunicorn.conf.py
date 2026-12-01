def post_worker_init(worker):
    from mysite.telemetry import setup_telemetry

    setup_telemetry()
