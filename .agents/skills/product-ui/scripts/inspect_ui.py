"""Small offline smoke test. Only open trusted local HTML."""
from pathlib import Path
import argparse, json
from playwright.sync_api import sync_playwright

def inspect(path,widths):
    results=[]
    with sync_playwright() as pw:
        browser=pw.chromium.launch(channel="chrome")
        page=browser.new_page()
        page.route("**/*",lambda route:route.continue_() if route.request.url.startswith('file:') else route.abort())
        for width in widths:
            errors=[]
            def error(ex):
                errors.append(str(ex))
            page.on("pageerror",error)
            page.set_viewport_size({"width":width,"height":860})
            page.goto(path.resolve().as_uri())
            page.evaluate("document.fonts.ready")
            findings=page.evaluate("""()=> {
              let issues=[];
              if(Math.max(document.documentElement.scrollWidth,document.body.scrollWidth)>innerWidth+1) issues.push('page-overflow');
              if(!document.title.trim()) issues.push('missing-title');
              if(!document.documentElement.lang) issues.push('missing-language');
              const ids=Array.from(document.querySelectorAll('[id]'),el=>el.id);
              if(ids.length!==new Set(ids).size) issues.push('duplicate-id');
              return issues;
            }""")
            controls=page.get_by_role('button',name='',exact=True)
            for i in range(controls.count()):
                if controls.nth(i).is_visible():findings.append('unnamed-button')
            if errors:findings.append('javascript-error')
            results.append(dict(width=width,issues=findings))
            page.remove_listener('pageerror',error)
        browser.close()
    return results

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('file',type=Path)
    parser.add_argument('--widths',type=int,nargs='+',default=[320,390,800,1440])
    args=parser.parse_args()
    if not args.file.is_file() or args.file.suffix.lower() not in ('.html','.htm') or min(args.widths)<1:
        parser.error('Expected a local HTML file and positive widths')
    result=inspect(args.file,args.widths)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(int(any(r['issues'] for r in result)))
