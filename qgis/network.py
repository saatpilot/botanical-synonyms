"""JSON GET through QGIS' network stack (respects the QGIS proxy and SSL settings)."""

import json

from qgis.core import QgsBlockingNetworkRequest
from qgis.PyQt.QtCore import QUrl
from qgis.PyQt.QtNetwork import QNetworkRequest

USER_AGENT = b"QGIS saatpilot-botanical-synonyms/1.1 (+https://www.saatpilot.de)"


def _no_error():
    codes = getattr(QgsBlockingNetworkRequest, "ErrorCode", QgsBlockingNetworkRequest)
    return codes.NoError


def qgis_fetch(url):
    if not isinstance(url, str) or not url.startswith("https://"):
        raise RuntimeError("Refusing a non-HTTPS URL")
    request = QNetworkRequest(QUrl(url))
    request.setRawHeader(b"User-Agent", USER_AGENT)
    request.setRawHeader(b"Accept", b"application/json")
    blocking = QgsBlockingNetworkRequest()
    error = blocking.get(request, True)
    if error != _no_error():
        raise RuntimeError(blocking.errorMessage())
    return json.loads(bytes(blocking.reply().content()).decode("utf-8"))
