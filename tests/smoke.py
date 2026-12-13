"""Chromium smoke test for standalone AEROMET. CI uses actual HTTP navigation.
Use --embedded when the execution environment blocks local browser navigation.
"""
import functools, os, sys, threading
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
embedded = '--embedded' in sys.argv
server = None
if not embedded:
    server = ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
    threading.Thread(target=server.serve_forever, daemon=True).start()
try:
    with sync_playwright() as pw:
        executable = os.environ.get('CHROMIUM_EXECUTABLE')
        browser = pw.chromium.launch(headless=True, **({'executable_path': executable} if executable else {}))
        for width, height in [(1440, 900), (390, 844)]:
            page = browser.new_page(viewport={'width': width, 'height': height}, reduced_motion='reduce')
            errors, console_errors, requests = [], [], []
            page.on('pageerror', lambda e: errors.append(str(e)))
            page.on('console', lambda m: console_errors.append(m.text) if m.type == 'error' else None)
            page.on('request', lambda r: requests.append(r.url))
            if embedded:
                page.set_content((ROOT / 'index.html').read_text(encoding='utf-8'), wait_until='domcontentloaded')
            else:
                page.goto(f'http://127.0.0.1:{server.server_port}/index.html', wait_until='domcontentloaded')
            assert page.title().startswith('AEROMET OSS')
            assert page.locator('.oss-notice').is_visible()
            assert page.evaluate('document.characterSet') == 'UTF-8'
            assert page.evaluate('window.AEROMET_LESSONS.length') == 46
            labs = ['parcelLab','stabilityExperiment','windExperiment','frontExperiment','stormExperiment','mountainExperiment','thermalExperiment','coastExperiment','capeExperiment','soundingExperiment','cycloneExperiment']
            assert all(page.locator('#'+i).count() == 1 for i in labs)
            assert not page.locator('#load').is_visible()
            assert page.locator('#releaseCheck').count() == 0
            unsupported = ['autoBrief','sourcePack','vision','annotations','fusion','charts','radar','satellite','officialCharts']
            assert all(not page.locator('#'+i).is_visible() for i in unsupported)
            assert not page.locator('#daily').is_visible(), 'Fictional-data panels start after selecting Sample'
            expect(page.locator('#academyTitle')).not_to_be_empty()
            first_step = page.locator('#academyStepTitle').inner_text()
            page.locator('#academyNext').click()
            expect(page.locator('#academyStepTitle')).not_to_have_text(first_step)
            parcel_lcl = page.locator('#parcelLcl').inner_text()
            page.locator('#parcelT').focus()
            page.locator('#parcelT').press('ArrowRight')
            expect(page.locator('#parcelLcl')).not_to_have_text(parcel_lcl)
            page.locator('#ossDemo').click()
            page.wait_for_function("document.body.dataset.mode === 'demo'")
            assert '架空サンプル表示中' in page.locator('#status').inner_text()
            expect(page.locator('#daily')).to_be_visible()
            expect(page.locator('#metars')).to_contain_text('DEMO')
            expect(page.locator('#routePoints')).to_have_attribute('readonly', '')
            assert page.evaluate("async()=> (await fetch('/api/brief')).status") == 503
            for button in ['fieldDemo','frontDemo','synDemo','mechanismDemo','routeDemo']:
                page.locator('#'+button).click()
                if button == 'routeDemo':
                    expect(page.locator('#routeMode')).to_contain_text('DEMO')
                    expect(page.locator('#routeStatus')).to_contain_text('架空の固定経路')
                else:
                    expect(page.locator('#fieldDemo')).to_be_enabled()
                    expect(page.locator('#fieldMode')).to_contain_text('DEMO')
                    expect(page.locator('#fieldStatus')).to_contain_text('固定架空例')
            page.locator('#academyRecommended').click()
            assert '0 / 46' in page.locator('#academyProgress').inner_text()
            assert not errors, errors
            assert not console_errors, console_errors
            assert not any(r.startswith(('http://','https://')) and (embedded or not r.startswith(f'http://127.0.0.1:{server.server_port}/')) for r in requests), requests
            overflow = page.evaluate('Math.max(0, document.documentElement.scrollWidth - innerWidth)')
            print(f'PASS: Chromium {width}x{height}; academy explanation advances, parcel input updates LCL, 11 lab sections, fictional briefing, five sample controls, unsupported panels hidden, live API blocked; no page/console errors or external HTTP requests. Horizontal overflow: {overflow}px. Mode: {"embedded" if embedded else "HTTP"}.')
            page.close()
        browser.close()
finally:
    if server: server.shutdown()
