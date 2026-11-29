"""Constants for the Schlage integration."""

from datetime import timedelta
import logging

from aiohttp import ClientError
from pyschlage.exceptions import Error as SchlageError

DOMAIN = "schlage"
LOGGER = logging.getLogger(__package__)
MANUFACTURER = "Schlage"
UPDATE_INTERVAL = timedelta(seconds=30)

# The async client lets connection failures and timeouts through unwrapped.
API_ERRORS = (SchlageError, ClientError, TimeoutError)
