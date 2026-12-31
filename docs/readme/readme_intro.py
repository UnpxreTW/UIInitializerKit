"""做出依瀏覽器語言換字的 README 介紹圖。用法：readme_intro.py <文字.json> <輸出資料夾>；輸出 intro-light.svg、intro-dark.svg

Safari 看 systemLanguage；Chrome 在圖片裡不認它，改看瀏覽器自帶按鈕的寬度：中文「提交」「重設」短，放得進同一行，
後面那塊就停在第一行、露出中文；其他語言放不下，被擠到第二行，露出英文。
"""
import html,json,sys
J=json.load(open(sys.argv[1],encoding='utf-8'));H=J['height']
THEME={'light':dict(bg='#f6f8fa',rim='#d1d9e0',main='#1f2328',soft='#59636e',dot='#0b7a75'),'dark':dict(bg='#151b23',rim='#3d444d',main='#f0f6fc',soft='#9198a1',dot='#4cc2b8')}
def style(C):
    return f'''.p{{box-sizing:border-box;width:100%;height:{H}px;padding:30px 40px;border:1px solid {C["rim"]};border-radius:12px;background:{C["bg"]};color:{C["soft"]};display:flex;flex-direction:column;justify-content:center;font:17px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",Helvetica,Arial,sans-serif;overflow:hidden}}
.zh{{font-family:-apple-system,BlinkMacSystemFont,"PingFang TC","Noto Sans TC","Microsoft JhengHei",sans-serif}}
.p b{{display:block;font-size:38px;line-height:1.2;color:{C["main"]}}}.p p{{margin:8px 0 14px;font-size:21px;line-height:1.35;color:{C["main"]}}}.p ul{{margin:0;padding-left:20px}}.p li{{margin:6px 0}}.p li::marker{{color:{C["dot"]}}}
@media(max-width:560px){{.p{{padding:20px;font-size:15px}}.p b{{font-size:28px}}.p p{{font-size:18px;margin:6px 0 10px}}.p li{{margin:4px 0}}}}
.o{{position:relative;width:100%;height:{H}px;overflow:hidden}}
.f{{display:flex;flex-wrap:wrap;align-content:flex-start;width:8.6em;font:20px monospace}}
.k{{flex:none;height:{H}px;white-space:nowrap;visibility:hidden}}.k input{{all:unset;font:20px monospace;letter-spacing:1em}}
.m{{flex:none;width:1px;height:{H}px}}.m .p{{position:absolute;left:0}}.m .en{{margin-top:-{H}px}}'''
def pane(l,tag):
    d=J[l];return f'<div class="p {l}" lang="{tag}"><b>{html.escape(J["name"])}</b><p>{html.escape(d["line"])}</p><ul>'+''.join(f'<li>{html.escape(x)}</li>' for x in d['points'])+'</ul></div>'
X='xmlns="http://www.w3.org/1999/xhtml"';zh,en=pane('zh','zh-Hant-TW'),pane('en','en')
for theme,C in THEME.items():
    svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="{H}">
<title>{html.escape(J["name"])}</title>
<style>{style(C)}</style>
<switch>
<foreignObject systemLanguage="zh" width="100%" height="{H}"><div {X}>{zh}</div></foreignObject>
<foreignObject width="100%" height="{H}"><div {X} class="o"><div class="f"><div class="k"><input type="submit"/><input type="reset"/></div><div class="m">{zh}
{en}</div></div></div></foreignObject>
</switch>
</svg>
'''
    open(f'{sys.argv[2]}/intro-{theme}.svg','w',encoding='utf-8').write(svg);print(theme,len(svg.encode()),'bytes')
