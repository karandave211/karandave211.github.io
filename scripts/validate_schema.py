"""Validate JSON-LD entity relationships in rendered canonical pages."""
import json
from datetime import date
from html.parser import HTMLParser

PERSON = 'https://karandave-seo.github.io/#person'
SITE = 'https://karandave211.github.io/#website'
DOMAIN = 'https://karandave211.github.io'

class JsonLd(HTMLParser):
    def __init__(self):
        super().__init__(); self.active = False; self.buffer = []; self.blocks = []
    def handle_starttag(self, tag, attrs):
        if tag == 'script' and dict(attrs).get('type') == 'application/ld+json':
            self.active = True; self.buffer = []
    def handle_data(self, data):
        if self.active: self.buffer.append(data)
    def handle_endtag(self, tag):
        if tag == 'script' and self.active:
            self.blocks.append(''.join(self.buffer)); self.active = False

def validate_schema(html, url):
    errors = []
    try:
        scan = JsonLd(); scan.feed(html)
        assert len(scan.blocks) == 1, 'expected one JSON-LD block'
        data = json.loads(scan.blocks[0]); assert data['@context'] == 'https://schema.org'
        graph = data['@graph']; nodes = {n['@id']: n for n in graph}
        assert len(nodes) == len(graph), 'duplicate entity IDs'
        person = nodes[PERSON]; site = nodes[SITE]; page = nodes[url + '#webpage']
        assert person['@type'] == 'Person' and person['name'] == 'Karan Dave'
        assert person['url'] == 'https://karandave-seo.github.io/'
        assert site['@type'] == 'WebSite' and site['url'] == DOMAIN + '/'
        assert site['publisher']['@id'] == PERSON
        assert page['url'] == url and page['isPartOf']['@id'] == SITE and page['name']
        assert DOMAIN + '/#person' not in nodes, 'obsolete person ID'
        if url == DOMAIN + '/about/':
            assert page['@type'] == 'ProfilePage' and page['mainEntity']['@id'] == PERSON
            assert person['jobTitle'] == 'SEO Analyst'
        elif url == DOMAIN + '/contact/':
            assert page['@type'] == 'ContactPage'
        elif url in [DOMAIN + '/services/', DOMAIN + '/solutions/', DOMAIN + '/insights/']:
            assert page['@type'] == 'CollectionPage'
        else:
            assert page['@type'] == 'WebPage'
        articles = [n for n in graph if n['@type'] == 'Article']
        # Article template is identified by its visible archive marker, independently of schema.
        is_article = 'class="archive-note"' in html
        assert len(articles) == int(is_article), 'article markup/layout mismatch'
        assert len(nodes) == 3 + int(is_article), 'unexpected graph nodes'
        if is_article:
            a = articles[0]; assert a['@id'] == url + '#article' and a['url'] == url
            assert a['author']['@id'] == PERSON and a['publisher']['@id'] == PERSON
            assert a['mainEntityOfPage']['@id'] == page['@id']
            assert page['mainEntity']['@id'] == a['@id'] and a['headline']
            date.fromisoformat(a['datePublished'])
            assert 'href="/about/" rel="author"' in html, 'missing visible author link'
    except (AssertionError, KeyError, TypeError, ValueError) as e:
        errors.append('Structured data ' + url + ': ' + (str(e) or 'entity relationship failed'))
    return errors
