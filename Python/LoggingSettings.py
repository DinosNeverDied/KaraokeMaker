import logging
from pathlib import Path

# Settings
print_level = False
"""If true, prints the debug level like INFO or WARN. """
print_filename_only_first_time = True
"""If true, the filename will get an own single line everything it changes."""

# This variable is needed if print_filename_only_first_time is set true
previous_file_name = ""


def setup():
    """Sets up the logger."""
    global print_level
    global print_filename_only_first_time

    level_string = " %(levelname)s:" if print_level else ""
    # Replace the record factory by one where the filename extension is removed
    origin_factory_class = logging.getLogRecordFactory()

    def record_factory(*args, **kwargs):
        record = origin_factory_class(*args, **kwargs)
        record.filename = Path(record.filename).stem

        if print_filename_only_first_time:
            global previous_file_name
            if record.filename != previous_file_name:
                previous_file_name = record.filename
                print("\n" + record.filename)
            record.filename = ""

        return record

    logging.setLogRecordFactory(record_factory)

    for level in [logging.INFO, logging.WARNING, logging.ERROR]:
        logging.basicConfig(
            format=(
                f"[%(asctime)s]{level_string} %(message)s"
                if print_filename_only_first_time
                else "[%(asctime)s] %(filename)s: %(message)s"
            ),  # %(levelname) may be interesting, %(filename)s
            level=level,
            datefmt="%M:%S",  # %H for hour
        )
