"""Build a self-contained comparison page; selection only changes this specimen."""
from pathlib import Path
import json
import re
from html import escape

out = Path(__file__).resolve().parent
variants = json.loads((out/'variants.json').read_text())

def prefix_svg(svg, prefix):
    ids = re.findall(r'id="([^"]+)"', svg)
    for ident in ids:
        svg = svg.replace(f'id="{ident}"', f'id="{prefix}-{ident}"').replace(f'url(#{ident})', f'url(#{prefix}-{ident})')
    return svg

cards = ''.join(f'''<button class="choice" data-id="{v['id']}" aria-pressed="{'true' if i == 0 else 'false'}" aria-label="选择 {v['id'].upper()} {v['name']}">
  <span class="choice-title"><b>{v['id'].upper()}</b><span>{v['name']}</span><small>{v['stance']}</small></span>
  <span class="mark">{prefix_svg(v['svg'],v['id']+'-card')}</span>
  <span class="idea">{v['line']}</span>
</button>''' for i,v in enumerate(variants))
head = '''<!doctype html><html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>wutaghost · 幽灵字标方案</title>
<script>(()=>{let t;try{t=localStorage.getItem('wutaghost-theme')}catch{}document.documentElement.dataset.theme=t==='dark'||t==='light'?t:matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light'})()</script>
<style>
:root{--paper:#f2efe7;--surface:#fcfaf5;--ink:#24231f;--muted:#716d64;--line:#d5cfc3;--accent:#b94b35;color-scheme:light}
:root[data-theme=dark]{--paper:#292b33;--surface:#343741;--ink:#f2f0ed;--muted:#b6b9c5;--line:#555b6a;--accent:#b7bdfb;color-scheme:dark}
*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font-family:Inter,'PingFang SC','Microsoft YaHei',sans-serif}button,a{color:inherit}button{font:inherit;cursor:pointer}a{text-decoration:none}button:focus-visible,a:focus-visible{outline:2px solid var(--accent);outline-offset:5px}.wrap{max-width:1440px;margin:auto;padding:0 44px}header{padding:28px 0 24px;border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;gap:20px}header>a{font:22px Georgia,serif}.tools{display:flex;align-items:center;gap:24px;font-size:12px;color:var(--muted)}#theme{border:1px solid var(--line);border-radius:30px;padding:9px 16px;background:transparent;color:var(--ink)}.intro{padding:48px 0 34px;display:flex;align-items:end;justify-content:space-between;gap:30px}h1{font-family:'Songti SC','Noto Serif SC',serif;font-weight:400;font-size:clamp(28px,4vw,46px);margin:0 0 12px}p{margin:0;color:var(--muted);font-size:14px;line-height:1.8}.edition{font-size:11px;letter-spacing:.12em;color:var(--muted);white-space:nowrap}.choices{display:grid;grid-template-columns:1fr 1fr;gap:20px 28px}.choice{display:block;width:100%;text-align:left;border:1px solid var(--line);border-radius:3px;background:transparent;padding:22px 24px 20px;color:var(--ink)}.choice[aria-pressed=true]{border-color:var(--accent);background:var(--surface)}.choice:hover{background:var(--surface)}.choice-title{display:flex;align-items:baseline;gap:14px;font-size:15px}.choice-title b{font:14px monospace;color:var(--accent)}.choice-title small{margin-left:auto;font-size:11px;color:var(--muted)}.mark{display:block;margin:18px 0 12px}.mark svg{display:block;width:100%;height:150px}.idea{display:block;color:var(--muted);font-size:12px;line-height:1.6}.specimen{margin-top:54px;padding:26px 0 44px;border-top:1px solid var(--line)}.spec-head{display:flex;justify-content:space-between;align-items:center;gap:24px}.spec-head h2{font-size:18px;font-weight:400;margin:0 0 12px}.download{white-space:nowrap;font-size:12px;color:var(--accent);border-bottom:1px solid currentColor;padding-bottom:4px}.large{padding:45px 40px 35px}.large svg{display:block;width:100%;height:auto;max-height:300px}.nav-specimen{display:flex;align-items:center;justify-content:space-between;gap:20px;padding:22px 0;border-block:1px solid var(--line)}.small-mark{width:170px;max-width:45%}.small-mark svg{width:100%;height:48px;display:block}.sample-links{display:flex;gap:28px;font-size:12px;color:var(--muted)}.caption{font-size:11px;margin-top:14px;color:var(--muted)}footer{padding:28px 0 40px;font-size:12px;color:var(--muted);display:flex;justify-content:space-between}footer a{color:var(--accent)}
[data-theme=dark] body{background:radial-gradient(ellipse at 30% 0%,#dce3ff12,transparent 65%),var(--paper)}[data-theme=dark] .mark,[data-theme=dark] .large,[data-theme=dark] .small-mark{filter:drop-shadow(0 0 12px #dce3ff20)}[data-theme=dark] .choice[aria-pressed=true]{box-shadow:0 0 22px #dce3ff10}
@media(max-width:700px){.wrap{padding:0 20px}header{padding:20px 0}.tools{gap:12px}.intro{padding:32px 0 26px;display:block}.edition{display:none}.choices{grid-template-columns:1fr;gap:14px}.choice{padding:18px}.mark svg{height:125px}.choice-title small{font-size:10px}.large{padding:34px 0}.sample-links{gap:16px}.spec-head{align-items:start}.spec-head p{font-size:12px}footer{display:block;line-height:2}}
</style></head><body><div class="wrap"><header><a href="/">wutaghost</a><div class="tools"><a href="/">返回主页 ↗</a><button id="theme" type="button">暗色预览</button></div></header>
<section class="intro"><div><h1>把幽灵写进名字</h1><p>四种字形方向。点击方案，查看大字与导航尺寸。</p></div><span class="edition">WORDMARK STUDIES / 02</span></section>
<div class="choices">'''
foot = '''</div><section class="specimen" aria-live="polite"><div class="spec-head"><div><h2 id="selected-name"></h2><p id="selected-detail"></p></div><a class="download" id="download" download>下载字标 SVG ↗</a></div><div class="large" id="large"></div><div class="nav-specimen"><div class="small-mark" id="small"></div><div class="sample-links"><span>作品</span><span>关于</span><span>联系</span></div></div><p class="caption">导航尺寸预览</p></section><footer><span>由 wutaghost 的纸幽灵出发。</span><a href="wordmark-comparison.png" download>保存四版对比图 ↗</a></footer></div>
<script>
const variants=__DATA__;
function unique(svg,prefix){return svg.replace(/id="([^"]+)"/g,(_,id)=>`id="${prefix}-${id}"`).replace(/url\(#([^\)]+)\)/g,(_,id)=>`url(#${prefix}-${id})`)}
function select(id){const v=variants.find(v=>v.id===id);document.querySelectorAll('.choice').forEach(el=>el.setAttribute('aria-pressed',String(el.dataset.id===id)));document.getElementById('selected-name').textContent=`${id.toUpperCase()} · ${v.name}`;document.getElementById('selected-detail').textContent=v.detail;document.getElementById('large').innerHTML=unique(v.svg,'large');document.getElementById('small').innerHTML=unique(v.svg,'small');document.getElementById('download').href=v.file}
document.querySelectorAll('.choice').forEach(el=>el.addEventListener('click',()=>select(el.dataset.id)));select('a');
function syncTheme(){const dark=document.documentElement.dataset.theme==='dark';document.getElementById('theme').textContent=dark?'浅色预览':'暗色预览';document.getElementById('theme').setAttribute('aria-label',dark?'切换到浅色预览':'切换到暗色预览')}
document.getElementById('theme').addEventListener('click',()=>{const next=document.documentElement.dataset.theme==='dark'?'light':'dark';document.documentElement.dataset.theme=next;try{localStorage.setItem('wutaghost-theme',next)}catch{}syncTheme()});
window.addEventListener('storage',e=>{if(e.key==='wutaghost-theme'&&(e.newValue==='light'||e.newValue==='dark')){document.documentElement.dataset.theme=e.newValue;syncTheme()}});syncTheme();
</script></body></html>'''
(out/'index.html').write_text(head+cards+foot.replace('__DATA__',json.dumps(variants,ensure_ascii=False).replace('</','<\\/')))
(out/'README.md').write_text('''# wutaghost 字标探索 · 第二轮

打开 index.html 比较四版；也可在 Vite 开发服务器访问 /design/wordmark-study/index.html。
选择仅改变本页预览，下载链接给出对应 SVG。主站仅在首页大标题采用 A 版，其余文字保持原字体。正式资产位于 src/assets/wutaghost.svg。

- A 墨色幽灵：幽灵替代 o。
- B g 的化身：幽灵成为 g 的上部，保留下部回环。
- C 纸片来客：倾斜的轮廓幽灵融入墨迹连字。
- D 软线桌宠：自绘几何字母与轮廓幽灵。

A/B/C 的基础轮廓来自 Instrument Serif（SIL Open Font License 1.1），并定制了字形；D 为自绘笔画。交付物是转曲字标，不是修改后的字体文件。设计采用矢量路径制作，未使用图片生成模型。

generate.py 需要 fonttools、brotli；build-preview.py 仅用 Python 标准库。
运行 generate.py 后运行 build-preview.py 重建预览。PNG 由比较版 SVG 经 sharp 渲染。
''')
print(out/'index.html')
