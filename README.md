# Operating-System-final-project

Group 14 - Six Figure Generation Scripts

Each Python file generates one chart as a PNG in the current working directory.
The values are the reported aggregate statistics in the Group 14 preliminary report.
They do not recreate raw-record histograms or percentile/locality analyses because the
original CAMRESHMSA01-lvm0.csv file was not included in the supplied material.

Requirements:
    pip install matplotlib

Run one chart:
    python figure1_read_write_counts.py

Run all six:
    python figure1_read_write_counts.py
    python figure2_read_write_share.py
    python figure3_median_request_size.py
    python figure4_median_response_time.py
    python figure5_four_kib_share.py
    python figure6_busiest_hour.py
