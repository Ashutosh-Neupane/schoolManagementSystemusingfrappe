FROM frappe/erpnext:v16.63.0

USER root

# Copy school_saas app
COPY --chown=frappe:frappe ./school_saas /home/frappe/frappe-bench/apps/school_saas

USER frappe

WORKDIR /home/frappe/frappe-bench

# Install the app using pip
RUN /home/frappe/frappe-bench/env/bin/pip install --no-cache-dir -e /home/frappe/frappe-bench/apps/school_saas

USER frappe
