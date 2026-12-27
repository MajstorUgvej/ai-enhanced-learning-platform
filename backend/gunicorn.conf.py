"""Settings of the production web server. gunicorn reads this file on its own."""

bind = "0.0.0.0:8000"

# 2 x 4 = up to 8 requests at the same time. Measure and adjust in M7
workers = 2
threads = 4

# Print every request to the console
accesslog = "-"

# A tool for managing gunicorn while it runs. We don't use it; Kubernetes replaces containers
control_socket_disable = True
