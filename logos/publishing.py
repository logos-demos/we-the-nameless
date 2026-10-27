"""Local PDF/print/EPUB production, invoked only by explicit build commands."""
from __future__ import annotations

import datetime
import hashlib
import html
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from itertools import product
import uuid
import xml.etree.ElementTree as ET
import zipfile

from pipeline import HERE, ROOT, read_json, validate, write, digest, check_generated

sys.path.insert(0, str(ROOT / 'bin'))
from kdp_cover_geometry import geometry as kdp_geometry, tex_dimensions
from lulu_cover_geometry import geometry as lulu_geometry

TRIMS = {'7x10': (7, 10), '8.25x11': (8.25, 11)}


def ready(book, allow_partial=False, release=False):
    directory = HERE / book['id']
    corpus = read_json(directory / 'corpus.json', {})
    validate(corpus, require_ready=True, allow_partial=allow_partial and not release)
    check_generated(book)
    return corpus


def run(args, cwd, env=None):
    subprocess.run([str(x) for x in args], cwd=cwd, check=True, env=env)


def latex(book, source, work, prefix=''):
    directory = HERE / book['id']
    work = Path(work).resolve()
    work.mkdir(parents=True, exist_ok=True)
    cache = work / 'texmf-var'
    cache.mkdir(exist_ok=True)
    environment = {**os.environ, 'TEXMFVAR': str(cache)}
    for _ in range(2):
        run(['lualatex', '-interaction=nonstopmode', '-halt-on-error', '-file-line-error',
             '-recorder', '-output-directory=' + str(work), '-jobname=output',
             prefix + r'\input{' + source + '}'], directory, environment)
    log = (work / 'output.log').read_text(errors='replace')
    if 'Missing character:' in log or re.search(r'Overfull \\[hv]box', log):
        raise ValueError('Missing glyphs or overfull boxes in ' + str(work / 'output.log'))
    return work / 'output.pdf'


def copy_atomic(source, target):
    target = Path(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=target.parent, prefix='.' + target.name, delete=False) as stream:
        temp = Path(stream.name)
    try:
        shutil.copyfile(source, temp)
        os.replace(temp, target)
    finally:
        temp.unlink(missing_ok=True)


def pdf(book, allow_partial=False):
    corpus = ready(book, allow_partial)
    directory = HERE / book['id']
    prefix = r'\def\LogosPartial{' + str(int(not corpus['complete'])) + '}'
    output = latex(book, 'master.tex', directory / 'build/reading', prefix)
    copy_atomic(output, directory / 'master.pdf')


def cover(book):
    directory = HERE / book['id']
    output = latex(book, 'cover.tex', directory / 'build/front')
    copy_atomic(output, directory / 'cover.pdf')
    return output


def pdf_info(path):
    text = subprocess.check_output(['pdfinfo', str(path)], text=True)
    pages = re.search(r'^Pages:\s+(\d+)', text, re.M)
    dimensions = re.search(r'^Page size:\s+([\d.]+) x ([\d.]+) pts', text, re.M)
    if not pages or not dimensions:
        raise ValueError('Cannot read PDF page count or dimensions: ' + str(path))
    return int(pages[1]), float(dimensions[1]) / 72, float(dimensions[2]) / 72


def print_profile(action):
    match = re.fullmatch(r'(kdp|lulu)(?:-(paperback|hardcover))?(?:-(simplecover))?(?:-(original|vectorized))?(?:-(7x10|8\.25x11))?(?:-(build|vectorize|check))?', action)
    if not match:
        raise ValueError('Print target: kdp|lulu[-paperback|-hardcover][-original|-vectorized][-7x10|-8.25x11][-build|-check]')
    provider, binding, _, processing, trim, stage = match.groups()
    return dict(provider=provider, binding=binding or 'paperback', processing=processing or ('vectorized' if provider == 'kdp' else 'original'),
                trim=trim or ('8.25x11' if provider == 'kdp' and binding == 'hardcover' else '7x10'), stage=stage or 'all')


def target_suffixes():
    for provider, binding, style, processing, trim, stage in product(('kdp', 'lulu'),
            ('', 'paperback', 'hardcover'), ('', 'simplecover'), ('', 'original', 'vectorized'),
            ('', '7x10', '8.25x11'), ('', 'build', 'vectorize', 'check')):
        yield '-'.join(x for x in (provider, binding, style, processing, trim, stage) if x)


def plan(book, action):
    profile = print_profile(action)
    if profile['stage'] == 'build':
        profile['processing'] = 'original'
    elif profile['stage'] == 'vectorize':
        profile['processing'] = 'vectorized'
    base = f"{book['slug']}-{{kind}}-{profile['binding']}-{profile['trim']}-{{processing}}.pdf"
    profile['outputs'] = [str(Path(book['id']) / 'pub' / profile['provider'] / base.format(kind=kind, processing=processing))
        for processing in (('original', 'vectorized') if profile['processing'] == 'vectorized' else ('original',))
        for kind in ('cover', 'interior')]
    corpus = read_json(HERE / book['id'] / 'corpus.json', {})
    profile['source_complete'] = corpus.get('complete', False)
    profile['text_ready'] = bool(corpus.get('complete') and corpus.get('records') and
                                 all(r.get('nt') and r.get('alignment') for r in corpus['records']))
    return profile


def vectorize(source, target):
    # Same glyph-outline conversion used in the main print pipeline. Work with
    # a temporary output so a failed conversion preserves a previous artifact.
    with tempfile.TemporaryDirectory(dir=target.parent) as staging:
        output = Path(staging) / 'outlined.pdf'
        run(['gs', '-q', '-dSAFER', '-dBATCH', '-dNOPAUSE', '-sDEVICE=pdfwrite',
             '-dNoOutputFonts', '-dCompatibilityLevel=1.3', '-dAutoRotatePages=/None',
             '-dDownsampleColorImages=false', '-dDownsampleGrayImages=false',
             '-dDownsampleMonoImages=false', '-sOutputFile=' + str(output), source], ROOT)
        fonts = subprocess.check_output(['pdffonts', str(output)], text=True).splitlines()
        if len([line for line in fonts[2:] if line.strip()]):
            raise ValueError('Vectorization left font objects in ' + str(output))
        if pdf_info(output) != pdf_info(source):
            raise ValueError('Vectorization changed PDF geometry')
        copy_atomic(output, target)


def check_print(book, profile, output_dir=None):
    directory = HERE / book['id']
    output = Path(output_dir) if output_dir else directory / 'pub' / profile['provider']
    stem = f"{book['slug']}-{{kind}}-{profile['binding']}-{profile['trim']}-{profile['processing']}.pdf"
    interior, cover_path = (output / stem.format(kind=k) for k in ('interior', 'cover'))
    pages, width, height = pdf_info(interior)
    if pages % 2 or any(abs(a - b) > 0.01 for a, b in zip((width, height), TRIMS[profile['trim']])):
        raise ValueError('Interior has an odd page count or wrong trim')
    minimum, maximum = ((76, 550) if profile['binding'] == 'hardcover' else (24, 828)) if profile['provider'] == 'kdp' else ((24, 800) if profile['binding'] == 'hardcover' else (32, 800))
    if not minimum <= pages <= maximum:
        raise ValueError(f"{profile['provider']} {profile['binding']} page count {pages} is outside configured {minimum}..{maximum}; split this work into volumes")
    geometry = kdp_geometry if profile['provider'] == 'kdp' else lulu_geometry
    g = geometry(pages, width, height, 'premium-color', profile['binding'])
    cover_pages, cw, ch = pdf_info(cover_path)
    if cover_pages != 1 or abs(cw - g['width']) > .01 or abs(ch - g['height']) > .01:
        raise ValueError('Cover wrap does not match the finished interior')
    for path in (interior, cover_path):
        fonts = subprocess.check_output(['pdffonts', str(path)], text=True).splitlines()[2:]
        if profile['processing'] == 'vectorized' and any(line.strip() for line in fonts):
            raise ValueError('Vectorized artifact still contains fonts')
        if profile['processing'] == 'original' and any(re.search(r'\sno\s+(?:yes|no)\s+(?:yes|no)\s+\d+\s+\d+\s*$', line) for line in fonts):
            raise ValueError('Original PDF contains unembedded fonts')
        run(['qpdf', '--check', path], ROOT)
    return dict(pages=pages, trim=[width, height], geometry=g, checks='page count, trim, wrap, fonts, qpdf',
                remaining='Visual proof, barcode safe area, platform calculator/template and upload review remain.')


def print_book(book, action, plan_only=False, allow_partial=False):
    profile = plan(book, action)
    if plan_only:
        print(json.dumps(profile, indent=2))
        return
    # A partial witness may be read, but is never silently packaged for release.
    corpus = ready(book, allow_partial, release=True)
    directory = HERE / book['id']
    output = directory / 'pub' / profile['provider']
    output.mkdir(parents=True, exist_ok=True)
    stem = f"{book['slug']}-{{kind}}-{profile['binding']}-{profile['trim']}-{{processing}}.pdf"
    report_path = output / f"{book['slug']}-{profile['binding']}-{profile['trim']}-{profile['processing']}-report.json"
    if profile['stage'] == 'check':
        report = read_json(report_path, {})
        if report.get('corpus_sha256') != digest(directory / 'corpus.json'):
            raise ValueError('Publication report does not match current corpus; rebuild this edition')
        for name, checksum in report.get('files', {}).items():
            if not (output / name).exists() or digest(output / name) != checksum:
                raise ValueError('Publication file changed since validation: ' + name)
        print(json.dumps(check_print(book, profile), indent=2))
        return
    if profile['stage'] == 'vectorize':
        original_report = read_json(output / f"{book['slug']}-{profile['binding']}-{profile['trim']}-original-report.json", {})
        if original_report.get('corpus_sha256') != digest(directory / 'corpus.json'):
            raise ValueError('Original publication report is absent or stale; run the -build stage first')
        for name, checksum in original_report.get('files', {}).items():
            if not (output / name).exists() or digest(output / name) != checksum:
                raise ValueError('Original publication file changed: ' + name)
        for kind in ('interior', 'cover'):
            source = output / stem.format(kind=kind, processing='original')
            if not source.exists():
                raise ValueError('Build originals first: ' + str(source))
        with tempfile.TemporaryDirectory(dir=output) as staging:
            staging = Path(staging)
            for kind in ('interior', 'cover'):
                vectorize(output / stem.format(kind=kind, processing='original'),
                          staging / stem.format(kind=kind, processing='vectorized'))
            checked = {**profile, 'processing':'vectorized'}
            report = check_print(book, checked, staging)
            for path in staging.glob('*.pdf'):
                copy_atomic(path, output / path.name)
        profile['processing'] = 'vectorized'
        report.update(corpus_sha256=digest(directory / 'corpus.json'), profile=profile,
                      files={p.name:digest(p) for p in output.glob(stem.format(kind='*', processing='vectorized'))})
        write(output / f"{book['slug']}-{profile['binding']}-{profile['trim']}-vectorized-report.json", report)
        return
    width, height = TRIMS[profile['trim']]
    work = directory / 'build/print' / f"{profile['provider']}-{profile['binding']}-{profile['trim']}"
    prefix = rf'\def\LogosWidth{{{width}in}}\def\LogosHeight{{{height}in}}\def\CoverTrimWidth{{{width}}}\def\CoverTrimHeight{{{height}}}\def\LogosIncludeCover{{0}}'
    interior = latex(book, 'master.tex', work / 'interior', prefix)
    pages, actual_width, actual_height = pdf_info(interior)
    minimum, maximum = ((76, 550) if profile['binding'] == 'hardcover' else (24, 828)) if profile['provider'] == 'kdp' else ((24, 800) if profile['binding'] == 'hardcover' else (32, 800))
    if not minimum <= pages <= maximum:
        raise ValueError(f'Interior has {pages} pages; configured print range is {minimum}..{maximum}. Split this edition into volumes.')
    geometry = kdp_geometry if profile['provider'] == 'kdp' else lulu_geometry
    g = geometry(pages, actual_width, actual_height, 'premium-color', profile['binding'])
    show = int(pages >= (81 if profile['provider'] == 'lulu' else 79))
    safe_spine = max(g['spine'] - .125, .01)
    dimensions = tex_dimensions(g, actual_width, actual_height)
    dimensions += f'\\def\\CoverPanelWidthNumber{{{g["panel_width"]}}}\n'
    dimensions += f'\\def\\CoverBaselineNumber{{{g["wrap"] + (g["panel_height"] - actual_height) / 2}}}\n'
    dimensions += f'\\def\\CoverShowSpine{{{show}}}\n\\def\\CoverSpineTextWidth{{{safe_spine}in}}\n'
    dimensions += f'\\def\\CoverSpineLogoHeight{{{min(safe_spine / .78125, .6)}in}}\n'
    dimensions += f'\\def\\CoverSpineLogoWidth{{{min(safe_spine, .46875)}in}}\n'
    write(work / 'dimensions.tex', dimensions)
    wrap = latex(book, '../shared/wrap.tex', work / 'cover', prefix + r'\def\CoverDimensionsFile{' + str(work / 'dimensions.tex') + '}')
    if profile['stage'] == 'build':
        profile['processing'] = 'original'
    # Check a staged pair before publishing either file.
    with tempfile.TemporaryDirectory(dir=work) as staging:
        staging = Path(staging)
        for kind, source in (('interior', interior), ('cover', wrap)):
            target = staging / stem.format(kind=kind, processing='original')
            copy_atomic(source, target)
            if profile['processing'] == 'vectorized':
                vectorize(source, staging / stem.format(kind=kind, processing='vectorized'))
        report = check_print(book, profile, staging)
        published = [path.name for path in staging.glob('*.pdf')]
        # Validate both files before replacing either previously checked file.
        for path in staging.glob('*.pdf'):
            copy_atomic(path, output / path.name)
    report.update(corpus_sha256=digest(directory / 'corpus.json'), title=book['title'],
                  translation=book['english'], profile=profile,
                  files={name: digest(output / name) for name in published})
    write(output / f"{book['slug']}-{profile['binding']}-{profile['trim']}-{profile['processing']}-report.json", report)


def xhtml(title, body, language='en'):
    return ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n'
            '<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" '
            f'xml:lang="{language}" lang="{language}"><head><title>{html.escape(title)}</title>'
            '<meta charset="utf-8"/><link rel="stylesheet" href="style.css"/></head><body>' + body + '</body></html>')


def epub_files(book, corpus, cover_image=None):
    """EPUB3 content generation; separated from the build for synthetic tests."""
    records = validate(corpus, require_ready=True, allow_partial=True)
    title = book['title'] + ('' if corpus['complete'] else ' — Incomplete source edition')
    identifier = 'urn:uuid:' + str(uuid.uuid5(uuid.NAMESPACE_URL, 'https://logos-demos.invalid/' + book['id'] + ('' if corpus['complete'] else '/partial')))
    files = {'META-INF/container.xml': '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container"><rootfiles><rootfile full-path="EPUB/package.opf" media-type="application/oebps-package+xml"/></rootfiles></container>'}
    files['EPUB/style.css'] = 'body{font-family:serif;line-height:1.4;margin:5%;}h1,h2{text-align:center;}section.verse{margin:1.2em 0;border-bottom:1px solid #bbb;}p.original{font-family:Original,serif;color:#344651;}p{orphans:2;widows:2;}small{color:#666;}img{max-width:100%;max-height:95vh;}nav ol{list-style:none;}\n'
    manifest = ['<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>', '<item id="css" href="style.css" media-type="text/css"/>']
    spine, links, groups = [], [], {}
    for row in records:
        groups.setdefault((row['division'], row['chapter']), []).append(row)
    if cover_image:
        files['EPUB/cover.jpg'] = cover_image
        files['EPUB/cover.xhtml'] = xhtml(title, '<section epub:type="cover"><img src="cover.jpg" alt="' + html.escape(title, quote=True) + ' cover"/></section>')
        manifest += ['<item id="cover-image" href="cover.jpg" media-type="image/jpeg" properties="cover-image"/>', '<item id="cover" href="cover.xhtml" media-type="application/xhtml+xml"/>']
        spine.append('<itemref idref="cover"/>')
    for index, ((division, chapter), rows) in enumerate(sorted(groups.items()), 1):
        name, heading = f'chapter-{index:04}.xhtml', f"{book['title']} · {chapter}"
        body = '<section epub:type="chapter"><h1>' + html.escape(heading) + '</h1>'
        for row in sorted(rows, key=lambda r: int(r['unit'].split('-')[0])):
            original = '<br/>'.join(html.escape(line) for line in row.get('ot_lines', [row['ot']]))
            body += f'<section class="verse" id="v-{row["unit"]}"><small>{row["unit"]}</small><p class="original" lang="{book["language"]}" xml:lang="{book["language"]}">{original}</p><p lang="en" xml:lang="en">{html.escape(row["nt"])}</p></section>'
        files['EPUB/' + name] = xhtml(heading, body + '</section>')
        manifest.append(f'<item id="c{index}" href="{name}" media-type="application/xhtml+xml"/>')
        spine.append(f'<itemref idref="c{index}"/>')
        links.append(f'<li><a href="{name}">{html.escape(heading)}</a></li>')
    files['EPUB/nav.xhtml'] = xhtml(title, '<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>' + ''.join(links) + '</ol></nav>')
    files['EPUB/package.opf'] = ('<?xml version="1.0" encoding="utf-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="pub-id"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/">'
        f'<dc:identifier id="pub-id">{identifier}</dc:identifier><dc:title>{html.escape(title)}</dc:title><dc:language>en</dc:language><dc:language>{book["language"]}</dc:language><dc:publisher>Logos Demos</dc:publisher><dc:description>Original text with English scaffolding. {html.escape(book["english"]["translator"])}</dc:description>'
        '<meta property="dcterms:modified">2000-01-01T00:00:00Z</meta></metadata><manifest>' + ''.join(manifest) + '</manifest><spine>' + ''.join(spine) + '</spine></package>')
    return files


def write_epub(files, output):
    with zipfile.ZipFile(output, 'w') as archive:
        for name, content in [('mimetype', b'application/epub+zip'), *sorted(files.items())]:
            info = zipfile.ZipInfo(name, date_time=(2000, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_STORED if name == 'mimetype' else zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, content)


def original_font(book, text):
    """Embed a static, script-complete subset rather than a variable font/TTC."""
    from fontTools.ttLib import TTFont
    from fontTools import subset
    from fontTools.varLib.instancer import instantiateVariableFont
    result = subprocess.check_output(['fc-match', '-f', '%{file}\n%{index}', book['font']], text=True).splitlines()
    path, face = result[0], int(result[1] or '0') & 0xffff
    font = TTFont(path, fontNumber=face, recalcTimestamp=False)
    try:
        cmap = font.getBestCmap()
        missing = sorted({ord(c) for c in text if not c.isspace()} - set(cmap))
        if missing:
            raise ValueError('Original font lacks glyphs: ' + ', '.join(f'U+{c:04X}' for c in missing[:20]))
        options = subset.Options()
        options.layout_features = ['*']
        options.name_IDs = ['*']
        options.name_legacy = True
        options.name_languages = ['*']
        subsetter = subset.Subsetter(options=options)
        subsetter.populate(text=text)
        subsetter.subset(font)
        # Subset first: instantiating a complete CJK variable collection is
        # needlessly expensive even when an edition uses only a few glyphs.
        if 'fvar' in font:
            regular = {'wght':400, 'wdth':100}
            axes = {a.axisTag:min(a.maxValue, max(a.minValue, regular.get(a.axisTag, a.defaultValue)))
                    for a in font['fvar'].axes}
            instantiateVariableFont(font, axes, inplace=True)
        buffer = io.BytesIO()
        font.save(buffer)
        suffix = '.otf' if 'CFF ' in font or 'CFF2' in font else '.ttf'
        return 'original' + suffix, 'font/otf' if suffix == '.otf' else 'font/ttf', buffer.getvalue()
    finally:
        font.close()


def check_epub(path):
    with zipfile.ZipFile(path) as archive:
        if archive.namelist()[0] != 'mimetype' or archive.getinfo('mimetype').compress_type != zipfile.ZIP_STORED or archive.read('mimetype') != b'application/epub+zip':
            raise ValueError('Invalid EPUB mimetype entry')
        for name in archive.namelist():
            if name.endswith(('.xml', '.opf', '.xhtml')):
                ET.fromstring(archive.read(name))
    run(['epubcheck', path], ROOT)


def ebook(book, release=False, allow_partial=False):
    corpus = ready(book, allow_partial, release)
    directory = HERE / book['id']
    cover_pdf = cover(book)
    work = directory / 'build/ebook'
    work.mkdir(parents=True, exist_ok=True)
    run(['pdftocairo', '-jpeg', '-singlefile', '-scale-to', '2560', cover_pdf, work / 'cover'], ROOT)
    files = epub_files(book, corpus, (work / 'cover.jpg').read_bytes())
    fontname, media, font_bytes = original_font(book, ''.join(r['ot'] for r in corpus['records']))
    files['EPUB/' + fontname] = font_bytes
    files['EPUB/package.opf'] = files['EPUB/package.opf'].replace('</manifest>', f'<item id="original-font" href="{fontname}" media-type="{media}"/></manifest>')
    files['EPUB/style.css'] += f'@font-face{{font-family:Original;src:url("{fontname}");}}'
    temp = work / (book['slug'] + '.epub')
    write_epub(files, temp)
    check_epub(temp)
    copy_atomic(temp, directory / 'ebook' / (book['slug'] + '.epub'))
