"""Outline the existing typeface and author four independent wordmark studies.
Run from the project root with fonttools + brotli installed. No homepage edits.
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
import json
from html import escape

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
FONT = ROOT / 'node_modules/@fontsource/instrument-serif/files'
# A full ghost silhouette, with eyes cut through the ink rather than painted white.
GHOST = 'M24 18C38 122 30 287 57 379C82 468 135 516 203 516C280 516 334 469 357 379C384 287 372 122 386 18Q358-8 328 25Q302 56 275 22Q249-13 220 20Q193 55 167 20Q140-13 114 22Q87 56 59 25Q30-8 24 18Z'
EYES = 'M130 325a18 26 0 1 0 36 0a18 26 0 1 0-36 0ZM240 325a18 26 0 1 0 36 0a18 26 0 1 0-36 0Z'


def font_data(style):
    font = TTFont(FONT / f'instrument-serif-latin-400-{style}.woff2')
    return font.getGlyphSet(), font.getBestCmap()


def outline(glyph, glyphs):
    pen = SVGPathPen(glyphs)
    glyph.draw(pen)
    return pen.getCommands()


def serif(version):
    glyphs, cmap = font_data('italic' if version == 'c' else 'normal')
    pieces, x = [], 60
    for index, char in enumerate('wutaghost'):
        glyph = glyphs[cmap[ord(char)]]
        d = outline(glyph, glyphs)
        extra, defs, mask = '', '', ''
        if version == 'a' and char == 't':
            # Trim the crossbar like a folded paper tab; the main stem stays whole.
            ident = f'fold-t-{index}'
            defs = f'<defs><mask id="{ident}" maskUnits="userSpaceOnUse" x="-50" y="-260" width="800" height="1100"><rect x="-50" y="-260" width="800" height="1100" fill="white"/><path d="M197 482H250V530Z" fill="black"/></mask></defs>'
            mask = f' mask="url(#{ident})"'
        if version == 'a' and char == 'g':
            defs = '<defs><mask id="fold-g" maskUnits="userSpaceOnUse" x="-50" y="-260" width="800" height="1100"><rect x="-50" y="-260" width="800" height="1100" fill="white"/><path d="M254 505H410V620H254Z" fill="black"/></mask></defs>'
            mask = ' mask="url(#fold-g)"'
            extra = '<path d="M257 500Q265 563 318 568L375 568L346 535L315 538Q285 541 279 493Z"/>'
        if version == 'a' and char == 'o':
            d = GHOST + EYES
        if version == 'b' and char == 'g':
            # Keep the readable lower loop of g; its upper bowl becomes the ghost.
            defs = '<defs><mask id="ghost-g" maskUnits="userSpaceOnUse" x="-50" y="-260" width="800" height="1100"><rect x="-50" y="-260" width="800" height="1100" fill="white"/><rect x="-30" y="180" width="500" height="500" fill="black"/></mask></defs>'
            mask = ' mask="url(#ghost-g)"'
            extra = '<path d="M155 215L110 168L142 149L189 200Z"/>' + f'<path transform="translate(18 190) scale(.9 .63)" d="{GHOST+EYES}" fill-rule="evenodd"/>'
        if version == 'c' and char == 'o':
            d = ''
            extra = f'<g transform="matrix(.92 0 .18 1 -30 0)"><path d="{GHOST}" fill="none" stroke="currentColor" stroke-width="26" stroke-linejoin="round"/><ellipse cx="148" cy="325" rx="15" ry="24"/><ellipse cx="258" cy="325" rx="15" ry="24"/></g>'
        if version == 'c' and char == 's':
            extra = '<path d="M239 480C280 517 327 523 381 504L378 490C325 508 282 500 248 473Z"/>'
        if version == 'c' and char == 'g':
            extra = '<path d="M136-206C259-229 380-208 493-149C402-189 271-214 151-195Z"/>'
        if version == 'c' and index == 0:
            extra += '<path d="M48 442C17 490-22 501-55 481C-29 508 17 508 55 462Z"/>'
        pieces.append(f'<g transform="translate({x} 0)">{defs}<path d="{d}" fill-rule="evenodd"{mask}/>{extra}</g>')
        tracking = -12 if version == 'c' else -5
        if version == 'c' and index == 7:
            tracking = -32
        x += glyph.width + tracking
    return ''.join(pieces), x + 40


def geometric():
    # These strokes are newly drawn, rather than a second stock typeface.
    shapes = {
        'w': (520, 'M28 500L131 0L258 350L381 0L490 500'),
        'u': (390, 'M42 500V159Q42 5 190 5Q338 5 338 159V500M338 159V5'),
        't': (290, 'M128 664V115Q128 5 244 5M25 500H262'),
        'a': (390, 'M336 250C336 405 284 505 190 505C96 505 44 405 44 250C44 95 96-5 190-5C284-5 336 95 336 250ZM336 500V0'),
        'g': (390, 'M336 252C336 407 284 507 190 507C96 507 44 407 44 252C44 97 96-3 190-3C284-3 336 97 336 252ZM336 500V-62Q336-211 188-211Q105-211 57-169'),
        'h': (390, 'M43 740V0M43 258C43 592 337 578 337 301V0'),
        'o': (390, 'M337 250C337 405 285 505 190 505C95 505 43 405 43 250C43 95 95-5 190-5C285-5 337 95 337 250Z'),
        's': (350, 'M296 463C224 533 55 523 51 394C47 306 123 275 186 244C255 212 298 184 296 107C293-13 121-42 39 39'),
    }
    x, pieces = 60, []
    for index, char in enumerate('wutaghost'):
        width, d = shapes[char]
        if char == 'o':
            pieces.append(f'<g transform="translate({x} 0) scale(.94 .96)"><path d="{GHOST}" fill="none" stroke="currentColor" stroke-width="42" stroke-linejoin="round"/><ellipse cx="148" cy="325" rx="16" ry="24"/><ellipse cx="258" cy="325" rx="16" ry="24"/></g>')
        else:
            pieces.append(f'<path transform="translate({x} 0)" d="{d}" fill="none" stroke="currentColor" stroke-width="53" stroke-linejoin="round" stroke-linecap="round"/>')
        x += width + 50
    return ''.join(pieces), x + 10


def svg(body, width, version):
    # Outlined letters require no font download and invert through currentColor.
    return f'<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-label="wutaghost — concept {version.upper()}" viewBox="0 0 {width} 1080"><g transform="translate(0 805) scale(1 -1)" fill="currentColor">{body}</g></svg>'

specs = [
    dict(id='a', name='墨色幽灵', en='Ink ghost', line='让幽灵成为 o，一眼就能认出来。', detail='实心幽灵替代 o；眼睛从墨色中镂空，衬线端点保留折纸切口。', stance='鲜明 · 书刊感', file='a-folded-serif.svg'),
    dict(id='b', name='g 的化身', en='Ghost becomes g', line='幽灵长在 g 上，保留完整的字母节奏。', detail='g 的上半部变成幽灵；下方仍是回环的尾巴，角色与字母合成一个形状。', stance='巧思 · 字形融合', file='b-hidden-ghost.svg'),
    dict(id='c', name='纸片来客', en='Paper visitor', line='一只倾斜的纸幽灵，混进流动的墨迹里。', detail='o 改为有眼睛、波浪下摆的幽灵轮廓；搭配连写 st 和舒展的 g 尾巴。', stance='轻盈 · 私人落款', file='c-ink-ligature.svg'),
    dict(id='d', name='软线桌宠', en='Friendly outline', line='圆润的字与小幽灵，共用一套柔软线条。', detail='新画的几何字母配合轮廓幽灵 o，减少衬线装饰，强化角色的亲切感。', stance='亲切 · 现代', file='d-soft-geometry.svg'),
]
for item in specs:
    body, width = geometric() if item['id'] == 'd' else serif(item['id'])
    item['svg'] = svg(body, width, item['id'])
    item['width'] = width
    (OUT / item['file']).write_text(item['svg'])
(OUT / 'variants.json').write_text(json.dumps(specs, ensure_ascii=False, indent=2))

# A static contact sheet accompanies the interactive specimen, useful in chat.
board = ['<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1030" viewBox="0 0 1600 1030">', '<rect width="1600" height="1030" fill="#f2efe7"/>', '<text x="64" y="63" fill="#24231f" font-family="Georgia,serif" font-size="30">wutaghost / Wordmark studies</text>', '<text x="1536" y="60" text-anchor="end" fill="#716d64" font-family="Arial,sans-serif" font-size="14" letter-spacing="2">FOUR DIRECTIONS · 2026</text>']
for index, item in enumerate(specs):
    x = 64 + index % 2 * 776
    y = 115 + index // 2 * 446
    board.append(f'<path d="M{x} {y}H{x+696}" stroke="#cbc5b8"/>')
    board.append(f'<text x="{x}" y="{y+40}" fill="#b94b35" font-family="Arial,sans-serif" font-size="16">{item["id"].upper()}</text><text x="{x+32}" y="{y+40}" fill="#716d64" font-family="Arial,sans-serif" font-size="16">{escape(item["en"])}</text>')
    mark = item['svg'].replace('<svg ',f'<svg x="{x}" y="{y+80}" width="696" height="220" color="#24231f" ',1)
    # Every nested mask needs a board-specific ID if marks are reused later.
    board.append(mark)
    board.append(f'<text x="{x}" y="{y+353}" fill="#918b80" font-family="Arial,sans-serif" font-size="10" letter-spacing="2">SMALL SIZE</text>')
    board.append(item['svg'].replace('<svg ',f'<svg x="{x+108}" y="{y+319}" width="174" height="54" color="#24231f" ',1).replace('fold-t-', f'small-{index}-t-').replace('fold-g',f'small-{index}-g').replace('ghost-g',f'small-{index}-ghost-g'))
    board.append(f'<rect x="{x+390}" y="{y+312}" width="306" height="71" rx="3" fill="#24231f"/>')
    board.append(item['svg'].replace('<svg ',f'<svg x="{x+418}" y="{y+318}" width="250" height="58" color="#f2efe7" ',1).replace('fold-t-', f'dark-{index}-t-').replace('fold-g',f'dark-{index}-g').replace('ghost-g',f'dark-{index}-ghost-g'))
board.append('</svg>')
(OUT / 'wordmark-comparison.svg').write_text(''.join(board))
