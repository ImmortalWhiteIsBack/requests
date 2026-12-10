from requests.cookies import RequestsCookieJar


def test_multiple_domains_uses_distinct_nonempty_cookie_domains():
    same_domain = RequestsCookieJar()
    same_domain.set("a", "1", domain="example.com")
    same_domain.set("b", "2", domain="example.com")
    assert not same_domain.multiple_domains()

    different_domains = RequestsCookieJar()
    different_domains.set("a", "1", domain="example.com")
    different_domains.set("b", "2", domain="other.com")
    assert different_domains.multiple_domains()

    no_domain = RequestsCookieJar()
    no_domain.set("a", "1")
    no_domain.set("b", "2")
    assert not no_domain.multiple_domains()
