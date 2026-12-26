
import ipaddress
import socket
from urllib.parse import urlparse


def validate_target_url(url: str) -> None:
    parsed = urlparse(url)

    # Allow only HTTP and HTTPS
    if parsed.scheme not in ("http", "https"):
        raise ValueError("Only HTTP and HTTPS URLs are allowed.")

    if not parsed.hostname:
        raise ValueError("Invalid URL: hostname is missing.")

    if parsed.username or parsed.password:
        raise ValueError("URLs containing credentials are not allowed.")

    hostname = parsed.hostname.lower().rstrip(".")

    # Block local and special hostnames
    blocked_hosts = {
        "localhost",
        "metadata.google.internal",
        "metadata.google",
    }

    if (
        hostname in blocked_hosts
        or hostname.endswith((".localhost", ".local", ".internal"))
    ):
        raise ValueError("Access to local or internal hosts is blocked.")

    # Resolve the hostname and inspect all returned IP addresses
    try:
        addresses = socket.getaddrinfo(
            hostname,
            parsed.port or (443 if parsed.scheme == "https" else 80),
            type=socket.SOCK_STREAM
        )
    except socket.gaierror:
        raise ValueError("Hostname could not be resolved.")

    if not addresses:
        raise ValueError("Hostname did not resolve to an IP address.")

    for address in addresses:
        ip = ipaddress.ip_address(address[4][0])

        if not ip.is_global:
            raise ValueError(
                f"Access to non-public IP addresses is blocked: {ip}"
            )
