"""Private (not published). Fetches the Leis Complementares of Ceará from the ALECE ementário (www2.al.ce.gov.br).

    python -X utf8 fetch.py [--limit N]

One process, one request at a time, 3 s between requests (www2.al.ce.gov.br: robots.txt 404, no rules). Cache:
.cache/raw/<sha256(url)>, .cache/requests.jsonl. The list is the ementário page legislativo/ementario/lc.htm; every
lc<N>.htm page it links is fetched (newest first). Stops on 403/429/5xx.
"""
import argparse, hashlib, json, os, re, subprocess, sys, time
from pathlib import Path
from urllib.parse import urljoin

HERE = Path(__file__).resolve().parent
CACHE = HERE / '.cache'
RAW = CACHE / 'raw'
RAW.mkdir(parents=True, exist_ok=True)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36'
LIST = 'https://www2.al.ce.gov.br/legislativo/ementario/lc.htm'
_last = [0.0]


def get(url, delay=3.0):
    p = RAW / hashlib.sha256(url.encode()).hexdigest()
    if p.exists():
        return p.read_bytes()
    if Path(str(p) + '.404').exists():
        return None
    code = ''
    for i in range(4):
        w = delay - (time.time() - _last[0])
        if w > 0:
            time.sleep(w)
        r = subprocess.run(['curl', '-sS', '-L', '--compressed', '-m', '120', '-A', UA, '-o', str(p) + '.tmp',
                            '-w', '%{http_code}', url], capture_output=True)
        _last[0] = time.time()
        code = r.stdout.decode().strip()
        with open(CACHE / 'requests.jsonl', 'a', encoding='utf-8') as f:
            f.write(json.dumps({'url': url, 'status': code, 'at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())}) + '\n')
        if code == '200':
            os.replace(str(p) + '.tmp', p)
            return p.read_bytes()
        if code in ('404', '410'):
            Path(str(p) + '.404').touch()
            return None
        if code in ('403', '429') or code.startswith('5'):
            raise SystemExit(f'{url}: HTTP {code}, stopping this host')
        time.sleep(10 * (i + 1))
    raise SystemExit(f'{url}: {code}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--limit', type=int, default=0)
    a = ap.parse_args()
    s = get(LIST).decode('cp1252', 'replace')
    urls = []
    for h in re.findall(r'(?i)href="([^"]+)"', s):
        if re.search(r'(?i)(?:^|/)lc\d+[a-z]?\.htm$', h):
            u = urljoin(LIST, h)
            if u not in urls:
                urls.append(u)
    (CACHE / 'lc-urls.json').write_text(json.dumps(urls, indent=0), encoding='utf-8')
    print(len(urls), 'pages', flush=True)
    if a.limit:
        urls = urls[:a.limit]
    for n, u in enumerate(urls):
        get(u)
        if n % 20 == 0:
            print(n, u, flush=True)
    (CACHE / 'fetch-done').write_text(time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()), encoding='utf-8')
    print('done', flush=True)


if __name__ == '__main__':
    sys.exit(main())
