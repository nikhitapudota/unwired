import ssl, socket, random

def check_ssl(url):
    hostname = url.replace("https://", "").replace("http://", "").split("/")[0]
    try:
        ctx = ssl.create_default_context()
        with ctx.wrap_socket(socket.socket(), server_hostname=hostname) as s:
            s.settimeout(5)
            s.connect((hostname, 443))
            cert = s.getpeercert()
        return cert
    except Exception:
        return None


def random_fact():
    facts = [
        "Most websites use at least 3 tracking scripts on every page.",
        "Using HTTPS ensures your connection is encrypted and secure.",
        "Fingerprinting scripts can identify you even without cookies.",
        "Privacy-focused browsers like Brave and Firefox block trackers by default.",
        "GDPR and CCPA require sites to disclose how they track users."
    ]
    return random.choice(facts)
