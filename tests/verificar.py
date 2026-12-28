"""Pruebas sobre el repositorio completo, sin enviar consultas a servicios externos."""
import contextlib, functools, http.server, threading, time
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
ROOT=Path(__file__).resolve().parents[1]
ART=ROOT/'test-results';ART.mkdir(exist_ok=True)
assert len(list((ROOT/'assets/actas').glob('*.docx')))==58
assert len(list((ROOT/'assets/vistas').glob('*.webp')))==58
html=(ROOT/'index.html').read_text(encoding='utf-8')
assert 'infopol-ui-20261227.js' in html and 'infopol-ui-20261227.css' in html
assert (ROOT/'sw.js').exists()
class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/'
with sync_playwright() as p:
    browser=p.chromium.launch(args=['--no-sandbox']);ctx=browser.new_context(viewport={'width':1440,'height':900},accept_downloads=True)
    # The original page uses external weather, statistics and other resources. Do not hit them in CI.
    ctx.route('**/*',lambda r:r.continue_() if r.request.url.startswith(url) else r.abort())
    page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    try:
        page.goto(url,wait_until='domcontentloaded');page.wait_for_function('window.IP27_READY===true')
        expect(page.locator('.ip27-pin').first).to_be_visible();page.screenshot(path=str(ART/'inicio.png'))
        page.get_by_role('button',name='Personalizar',exact=True).click();expect(page.locator('#ip27-preferences')).to_be_visible();page.get_by_role('checkbox',name='Sismos recientes').uncheck();page.get_by_role('button',name='Cerrar',exact=True).click();expect(page.locator('#ip-feed-quakes').locator('xpath=ancestor::article')).to_be_hidden()
        page.evaluate("show('actas')");page.wait_for_function("document.querySelectorAll('#docresults>.acta-card').length===30",timeout=30000)
        page.get_by_role('button',name='Cuadrícula',exact=True).click();expect(page.locator('#docresults')).to_have_attribute('data-ip27-view','grid');expect(page.locator('#docresults .ip27-thumb').first).to_be_visible();page.screenshot(path=str(ART/'actas.png'))
        page.locator('#docresults .cp34-eye').first.click();expect(page.locator('#cp34-dialog')).to_be_visible();page.locator('#cp34-dialog').get_by_role('button',name='Cerrar vista previa').click()
        page.get_by_role('button',name='Lista',exact=True).click();page.locator('#docquery').fill('derechos');expect(page.locator('#docresults .acta-card').first).to_be_visible();assert page.locator('#docresults .acta-card').count()<30
        with page.expect_download() as d:page.locator('#docresults .acta-download').first.click()
        assert d.value.suggested_filename.endswith('.docx')
        page.evaluate("show('consulta')");page.locator('#query').fill('hurto');page.wait_for_function("document.querySelector('#results').innerText.toLowerCase().includes('hurto')",timeout=20000)
        page.evaluate("show('tips')");expect(page.locator('#tip-catalog')).to_be_visible();page.evaluate("show('reglamentos')");expect(page.locator('#regresults')).to_be_visible()
        page.evaluate("show('transito')");expect(page.locator('#ip27-infraccionario')).to_be_visible();page.locator('#ip27-infraccionario input').fill('199');expect(page.locator('#ip27-infraccionario .ip27-infra-row').first).to_be_visible()
        page.evaluate("show('novedades')");expect(page.locator('#cp31-news article').first).to_be_visible();page.evaluate("show('favoritos')");expect(page.locator('#ip27-space-recent')).to_be_visible()
        page.wait_for_function('navigator.serviceWorker.controller !== null',timeout=20000)
        page.get_by_role('button',name='Preparar biblioteca sin conexión').click();page.wait_for_function("document.querySelector('.ip27-offline [role=status]').textContent.includes('recursos guardados')",timeout=120000)
        ctx.set_offline(True);page.goto(url,wait_until='domcontentloaded');page.wait_for_function('window.IP27_READY===true');page.evaluate("show('actas')");page.wait_for_function("document.querySelectorAll('#docresults>.acta-card').length===30",timeout=30000);ctx.set_offline(False)
        page.set_viewport_size({'width':390,'height':844});page.evaluate("show('inicio')");assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+2');page.screenshot(path=str(ART/'movil.png'))
        # Responsive layout, including touch-size and square action buttons.
        for width in (360,390,768,1024):
            page.set_viewport_size({'width':width,'height':900})
            page.evaluate("show('inicio')")
            expect(page.locator('#ip-dock .ip-dock-label').first).to_be_visible()
            assert page.evaluate("""() => { const h=document.querySelector('#inicio .rumbo-hero'), a=h.querySelector('.rumbo-header-art'); const r=h.getBoundingClientRect(), s=a.getBoundingClientRect(); return Math.abs(r.width-s.width)<4 && Math.abs(r.height-s.height)<4; }"""), f'Hero: {width}'
            page.evaluate("show('actas')")
            for mode in ('list','grid'):
                page.locator(f'.ip27-acta-toolbar [data-mode="{mode}"]').click()
                card=page.locator('#docresults>.acta-card').first
                expect(card).to_be_visible()
                for action in ('.ms-bookmark','.cp34-eye'):
                    rect=card.locator(action).bounding_box()
                    assert rect and abs(rect['width']-44)<1.5 and abs(rect['height']-44)<1.5, (width,mode,action,rect)
                assert card.evaluate("""el => [...el.querySelectorAll('.ms-bookmark,.cp34-eye,.acta-download')].every(x=>{const r=x.getBoundingClientRect(), c=el.getBoundingClientRect();return r.left>=c.left-1&&r.right<=c.right+1})"""), (width,mode)
                page.screenshot(path=str(ART/f'actas-{width}-{mode}.png'))
            page.evaluate("show('inicio')")
            page.screenshot(path=str(ART/f'inicio-{width}.png'))
        page.evaluate("show('remuneraciones')")
        expect(page.locator('#ip-remu-content').get_by_text('$74.481',exact=True)).to_be_visible()
        expect(page.locator('#ip-remu-content').get_by_text('$118.109',exact=True)).to_be_visible()
        page.evaluate("show('novedades')")
        expect(page.locator('#cp31-news').get_by_text('Ley 21.866 · Reajuste y bonos del sector público',exact=True)).to_be_visible()
        assert not page.evaluate('window.IP27_ERRORS||[]'), page.evaluate('window.IP27_ERRORS||[]')
        assert not errors, errors
        print('OK: catálogo, búsqueda, descarga, vista previa, noticias, preferencias, infraccionario y consulta offline.')
    finally:
        if errors:(ART/'errores.txt').write_text('\n'.join(errors),encoding='utf-8')
        ctx.close();browser.close();server.shutdown()
