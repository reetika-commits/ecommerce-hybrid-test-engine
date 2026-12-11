import logging

def get_logger(name):
    logger=logging.getLogger(name=name)
    # Create a formatter
    formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    logger.setLevel(logging.DEBUG)
    if not logger.handlers:

        consol_handler=logging.StreamHandler()
        consol_handler.setFormatter(formatter)
        consol_handler.setLevel(logging.INFO)
        logger.addHandler(consol_handler)

        file_handler=logging.FileHandler("reports/app.log")
        file_handler.setFormatter(formatter)
        file_handler.setLevel(logging.DEBUG)
        logger.addHandler(file_handler)

    return logger
    