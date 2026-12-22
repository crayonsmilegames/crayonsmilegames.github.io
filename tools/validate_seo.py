from pathlib import Path
from html.parser import HTMLParser
from html import unescape
from urllib.parse import urljoin, urlsplit, unquote
from urllib.robotparser import RobotFileParser
import json
import re
import xml.etree.ElementTree as ET
from privacy_content import EFFECTIVE, SECTIONS
import terms_content
from build_brand_pages import PRODUCTS, KIDS_WORLD_UPDATE, launch_page_modified
from build_kids_world_content_pages import CONTENT_PAGES, content_url

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://crayonsmilegames.github.io/'
PLAY = 'https://play.google.com/store/apps/details?id=com.crayonsmile.somikidsworld&pcampaignid=web_share'
COLORING_PLAY = 'https://play.google.com/store/apps/details?id=com.crayonsmile.somicoloring&pcampaignid=web_share'

CONTENT_SLUGS = {p['slug'] for p in CONTENT_PAGES}
PRODUCT_STORE_URLS = {product['slug']: product['store'] for product in PRODUCTS if not product['upcoming']}
AI_AND_SEARCH_BOTS = [
    'Googlebot', 'Google-Extended', 'Bingbot', 'Yeti',
    'OAI-SearchBot', 'ChatGPT-User',
    'PerplexityBot', 'Perplexity-User',
    'Claude-SearchBot', 'Claude-User', 'ClaudeBot',
    'Applebot', 'DuckAssistBot',
]


class Document(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.tags = []
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))


def is_content_subpage(url):
    path = urlsplit(url).path
    match = re.match(r'^(?:/en)?/games/somi-kids-world/([^/]+)/$', path)
    return bool(match and match.group(1) in CONTENT_SLUGS)


pages = {}
for path in ROOT.rglob('*.html'):
    raw = path.read_bytes()
    assert not raw.startswith(b'\xef\xbb\xbf'), path
    assert b'\n' not in raw.replace(b'\r\n', b''), path
    s = raw.decode('utf-8')
    assert '\ufffd' not in s and '???' not in s, path
    url = BASE + path.relative_to(ROOT).as_posix().removesuffix('index.html')
    d = Document(s)
    pages[url] = (path, s, d)
    canonical = [a['href'] for t, a in d.tags if t == 'link' and a.get('rel') == 'canonical']
    assert canonical == [url], (path, canonical)
    llms_links = [a['href'] for t, a in d.tags if t == 'link' and a.get('rel') == 'alternate' and a.get('type') == 'text/plain']
    assert llms_links == [BASE + 'llms.txt'], (path, 'missing llms.txt alternate link', llms_links)
    assert sum(t == 'h1' for t, a in d.tags) == 1, path
    ids = [a['id'] for t, a in d.tags if 'id' in a]
    assert len(ids) == len(set(ids)), (path, 'duplicate IDs')
    alternates = {a['hreflang']: a['href'] for t, a in d.tags if t == 'link' and 'hreflang' in a}
    assert set(alternates) == {'ko', 'en', 'x-default'}, path
    for t, a in d.tags:
        link = a.get('href') or a.get('src') or a.get('data-img')
        if not link or link.startswith(('mailto:', 'data:')):
            continue
        absolute = urljoin(url, link)
        parsed = urlsplit(absolute)
        if parsed.hostname == 'play.google.com':
            assert absolute in PRODUCT_STORE_URLS.values(), (path, absolute)
        if parsed.hostname != 'crayonsmilegames.github.io':
            continue
        target = ROOT / unquote(parsed.path.lstrip('/'))
        if target.is_dir():
            target /= 'index.html'
        assert target.is_file(), (path, 'missing target', target)
        if parsed.fragment:
            assert re.search(r'id=["\']' + re.escape(unquote(parsed.fragment)) + r'["\']', target.read_text(encoding='utf-8')), (path, link)
    metadata = {a.get('name', a.get('property')): a.get('content') for t, a in d.tags if t == 'meta'}
    assert metadata['og:url'] == url
    for key in ['og:image', 'twitter:image']:
        assert metadata[key].startswith(BASE)
        img_target = ROOT / unquote(urlsplit(metadata[key]).path.lstrip('/'))
        assert img_target.is_file(), (path, key, img_target)
    assert metadata['google-site-verification'] == 'YDlAggfaaH7thYKa-m15mn3zrxZNiwUIRVmhH_BvYEw'
    assert 'max-image-preview:large' in metadata['robots']
    assert 'noindex' not in metadata['robots'].lower()
    assert metadata.get('description', '').strip(), path
    assert all('alt' in a for t, a in d.tags if t == 'img'), path
    schema = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', s, re.S)[1])
    apps = {item['@id']: item for item in schema['@graph'] if item['@type'] == 'SoftwareApplication'}
    graph = {item['@type']: item for item in schema['@graph']}
    assert {'Organization', 'WebSite'} <= set(graph), path
    assert graph['WebSite']['name'] == 'CrayonSmile'
    assert graph['WebSite']['alternateName'] == '\ud06c\ub808\uc6a9\uc2a4\ub9c8\uc77c'
    assert graph['WebSite']['url'] == BASE
    assert metadata['og:site_name'] == 'CrayonSmile', path
    for app in apps.values():
        assert app['url'] == url, (path, 'app must use its dedicated page')
        assert app['@id'] == url.replace('/en/', '/') + '#app', path
        assert graph['WebPage']['mainEntity']['@id'] == app['@id'], path
        assert graph['WebPage']['about']['@id'] == app['@id'], path
        assert 'aggregateRating' not in app and 'review' not in app
        assert (ROOT / unquote(app['image'].removeprefix(BASE))).is_file()
        if app.get('installUrl'):
            assert app['installUrl'] in PRODUCT_STORE_URLS.values()
            assert app['offers']['url'] == app['installUrl']
            assert app['offers']['price'] == '0'
    if 'BreadcrumbList' in graph:
        trail = graph['BreadcrumbList']['itemListElement']
        expected_positions = [1, 2, 3] if is_content_subpage(url) else [1, 2]
        assert [item['position'] for item in trail] == expected_positions, (path, trail)
        assert trail[-1]['item'] == url
        assert graph['WebPage']['breadcrumb']['@id'] == graph['BreadcrumbList']['@id']
    if '/terms/' in url:
        assert set(graph) == {'Organization', 'WebSite', 'WebPage', 'BreadcrumbList'}
        slug = url.split('/games/')[1].split('/')[0]
        assert graph['WebPage']['dateModified'] == launch_page_modified(urlsplit(url).path, terms_content.EFFECTIVE)
        assert graph['WebPage']['version'] == terms_content.VERSION
        assert terms_content.PACKAGES[slug] in s
        assert {key for key, _, _ in terms_content.sections(slug)} <= set(ids)
        assert any(t == 'main' and a.get('data-terms-app') == slug for t, a in d.tags)
        assert any(t == 'time' and a.get('datetime') == terms_content.EFFECTIVE for t, a in d.tags)
        language = '/en/' in url
        for key, heading, paragraphs in terms_content.sections(slug):
            section = re.search(r'<section class="policy-section" id="' + key + r'">(.*?)</section>', s, re.S)[1]
            assert f'<h2>{heading[language]}</h2>' in section
            assert re.findall(r'<p>(.*?)</p>', section, re.S) == [pair[language] for pair in paragraphs]
    elif '/privacy/' in url:
        assert set(graph) == {'Organization', 'WebSite', 'WebPage', 'BreadcrumbList'}
        assert graph['WebPage']['dateModified'] == launch_page_modified(urlsplit(url).path, EFFECTIVE)
        assert len([1 for t, a in d.tags if t == 'article' and 'data-app' in a]) == 4
        assert {id_ for id_, _, _ in SECTIONS} <= set(ids)
        assert any(t == 'time' and a.get('datetime') == EFFECTIVE for t, a in d.tags)
        assert ('/en/privacy/' if '/en/' not in url else '/privacy/') in [a.get('href') for t, a in d.tags if t == 'a' and a.get('lang')]
    elif is_content_subpage(url):
        assert {'Organization', 'WebSite', 'WebPage', 'FAQPage', 'BreadcrumbList'} <= set(graph)
        assert set(graph) <= {'Organization', 'WebSite', 'WebPage', 'FAQPage', 'BreadcrumbList', 'ItemList'}
        assert graph['WebPage']['about']['@id'] == BASE + 'games/somi-kids-world/#app'
        assert graph['WebPage']['dateModified'] == KIDS_WORLD_UPDATE
        assert 'somi-coloring' not in s, (path, 'separate coloring app promotion')
        assert COLORING_PLAY not in unescape(s)
        faqs = graph['FAQPage']['mainEntity']
        assert len(faqs) >= 3, (path, len(faqs))
        for item in faqs:
            id_ = item['@id'].split('#')[1]
            detail = re.search(r'<details id="' + re.escape(id_) + r'">(.*?)</details>', s, re.S)[1]
            q = unescape(re.search(r'<summary>(.*?)</summary>', detail, re.S)[1])
            a = unescape(re.search(r'<p>(.*?)</p>', detail, re.S)[1])
            assert q == item['name'] and a == item['acceptedAnswer']['text'], (path, id_)
    elif '/games/somi-kids-world/' in url:
        assert set(graph) == {'SoftwareApplication', 'Organization', 'WebPage', 'WebSite', 'FAQPage', 'BreadcrumbList'}
        assert set(apps) == {BASE + 'games/somi-kids-world/#app'}
        assert apps[BASE + 'games/somi-kids-world/#app']['installUrl'] == PLAY
        assert next(a['href'] for t, a in d.tags if t == 'a' and a.get('class') == 'nav-brand') == urlsplit(url).path
        assert 'somi-coloring' not in s, (path, 'separate coloring app promotion')
        assert COLORING_PLAY not in unescape(s)
        if '/en/' not in url:
            assert any(a.get('id') == 'panel-coloring' for t, a in d.tags), (path, 'built-in coloring activity missing')
        faqs = graph['FAQPage']['mainEntity']
        assert len(faqs) == 6
        for item in faqs:
            id_ = item['@id'].split('#')[1]
            detail = re.search(r'<details id="' + id_ + r'">(.*?)</details>', s, re.S)[1]
            q = unescape(re.search(r'<summary>(.*?)</summary>', detail, re.S)[1])
            a = unescape(re.search(r'<p>(.*?)</p>', detail, re.S)[1])
            assert q == item['name'] and a == item['acceptedAnswer']['text'], id_
    elif '/games/' in url:
        assert set(graph) == {'SoftwareApplication', 'Organization', 'WebPage', 'WebSite', 'BreadcrumbList'}
        assert len(apps) == 1
        app = next(iter(apps.values()))
        assert app['url'] == url
        assert app['name'] in unescape(s)
        assert app.get('alternateName') and app.get('inLanguage')
        assert len([1 for t, a in d.tags if t == 'dl' and a.get('class') == 'product-facts']) == 1
        slug = url.split('/games/')[1].split('/')[0]
        store_links = {a['href'] for t, a in d.tags if t == 'a' and urlsplit(a.get('href', '')).hostname == 'play.google.com'}
        if slug in PRODUCT_STORE_URLS:
            store = PRODUCT_STORE_URLS[slug]
            assert app['installUrl'] == app['downloadUrl'] == store
            assert store_links == {store}
            assert 'coming-notice' not in s
        else:
            assert not any(k in app for k in ['installUrl', 'downloadUrl', 'offers', 'releaseDate'])
            assert not store_links and 'coming-notice' in s
    else:
        assert set(graph) == {'Organization', 'WebSite', 'CollectionPage'}
        entries = graph['CollectionPage']['mainEntity']['itemListElement']
        assert len(entries) == 4
        assert len(set(item['url'] for item in entries)) == 4
        for item in entries:
            assert item['name'] in unescape(s)
            assert item['url'].removeprefix(BASE.rstrip('/')) in s
    assert sum(t == 'main' for t, a in d.tags) == 1
    print('PASS', path.relative_to(ROOT), 'metadata, links, encoding, schema/content parity')

expected_total = 44
assert len(pages) == expected_total, (len(pages), expected_total)
assert len([url for url in pages if '/terms/' in url]) == 8
assert len([url for url in pages if is_content_subpage(url)]) == 24
for url, (path, s, d) in pages.items():
    alts = {a['hreflang']: a['href'] for t, a in d.tags if t == 'link' and 'hreflang' in a}
    for alternate in alts.values():
        other = pages[alternate][2]
        assert url in [a.get('href') for t, a in other.tags if 'hreflang' in a]

urls = ET.parse(ROOT / 'sitemap.xml').findall('{*}url')
assert {u.find('{*}loc').text for u in urls} == set(pages)
robot = RobotFileParser()
robot.parse((ROOT / 'robots.txt').read_text(encoding='utf-8').splitlines())
all_crawl_targets = list(pages) + [BASE + 'llms.txt', BASE + 'llms-full.txt']
for agent in AI_AND_SEARCH_BOTS:
    assert all(robot.can_fetch(agent, target) for target in all_crawl_targets), agent
assert robot.site_maps() == [BASE + 'sitemap.xml']
print('PASS reciprocal hreflang, sitemap coverage (44 URLs) and search/AI crawler access')

# Validate llms.txt and llms-full.txt for AI search engines.
for fname in ('llms.txt', 'llms-full.txt'):
    raw = (ROOT / fname).read_bytes()
    assert not raw.startswith(b'\xef\xbb\xbf'), fname
    assert b'\n' not in raw.replace(b'\r\n', b''), fname
    txt = raw.decode('utf-8')
    assert '\ufffd' not in txt and '???' not in txt, fname
    for p in CONTENT_PAGES:
        for en in (False, True):
            full_u = BASE.rstrip('/') + content_url(p['slug'], en)
            assert full_u in txt, (fname, 'missing URL', full_u)
print('PASS llms.txt and llms-full.txt encoding and complete content URL coverage')

titles = [re.search(r'<title>(.*?)</title>', s, re.S)[1] for _, s, _ in pages.values()]
descriptions = [next(a['content'] for t, a in d.tags if t == 'meta' and a.get('name') == 'description') for _, _, d in pages.values()]
assert len(titles) == len(set(titles)), 'Duplicate page titles'
assert len(descriptions) == len(set(descriptions)), 'Duplicate descriptions'
reachable = set()
pending = [BASE]
while pending:
    current = pending.pop()
    if current in reachable:
        continue
    reachable.add(current)
    for tag, attrs in pages[current][2].tags:
        if tag != 'a' or 'href' not in attrs:
            continue
        target = urlsplit(urljoin(current, attrs['href']))._replace(fragment='', query='').geturl()
        if target in pages and target not in reachable:
            pending.append(target)
assert reachable == set(pages), ('Pages unreachable through ordinary links', set(pages) - reachable)
print(f'PASS unique titles/descriptions and crawlable links to all {len(pages)} pages')
