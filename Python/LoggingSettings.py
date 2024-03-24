import logging
from pathlib import Path


previous_file_name = ""


def setup(print_filename_only_first_time=True):
    """Sets up the logger."""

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
                "[%(asctime)s] %(levelname)s: %(message)s"
                if print_filename_only_first_time
                else "%(asctime)s] %(filename)s: %(message)s"
            ),  # %(levelname) may be interesting, %(filename)s
            level=level,
            datefmt="%M:%S",  # %H for hour
        )
