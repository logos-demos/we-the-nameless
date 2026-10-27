#!/usr/bin/env python3
"""One local command surface for twelve editions. Default: help, never a build."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import sys

from pipeline import CATALOG, HERE, ROOT, acquire_local, books, check_generated, fetch_repositories, export, locked, read_json, readme, status, tex, validate, write


def scaffold():
    for book in CATALOG:
        directory = HERE / book['id']
        for layer in ('src', 'ot', 'nt', 'tex', 'sources', 'pub/kdp', 'pub/lulu', 'ebook'):
            (directory / layer).mkdir(parents=True, exist_ok=True)
            (directory / layer / '.gitkeep').touch(exist_ok=True)
        files = {
            'Makefile': 'BOOK := ' + book['id'] + '\ninclude ../shared/book.mk\n',
            'master.tex': '% Simplified master; shared typesetting lives one level up.\n\\input{book.tex}\n\\input{../shared/interior.tex}\n',
            'cover.tex': '% Standalone front cover; print wraps use the same artwork.\n\\input{../shared/front.tex}\n',
            'content.tex': '% No chapters with verified bilingual alignment yet.\n',
        }
        chapter_label = 'Tablet' if book['civilization'] == 'babylon' else 'Book' if book['civilization'] in ('greece', 'rome') else 'Chapter'
        files['book.tex'] = ('% Book-specific semantic settings.\n\\def\\BookTitle{' + tex(book['title']) + '}\n'
            '\\def\\OriginalFontName{' + book['font'] + '}\n\\def\\OriginalLanguage{' + book['language'] + '}\n'
            '\\def\\ChapterLabel{' + chapter_label + '}\n'
            '\\def\\OriginalCJK{' + str(int(book['language'].startswith('zh'))) + '}\n'
            '\\def\\OriginalDevanagari{' + str(int(book['language'].startswith('sa'))) + '}\n'
            '\\def\\OriginalBrahmi{' + str(int(book['language'] == 'sa-Brah')) + '}\n'
            '\\ifdefined\\CoverTrimWidth\\else\\def\\CoverTrimWidth{7}\\fi\n'
            '\\ifdefined\\CoverTrimHeight\\else\\def\\CoverTrimHeight{10}\\fi\n')
        files['edition.tex'] = (tex(book['title']) + '. Original text and English scaffolding.\\par\n'
            'English: ' + tex(book['english']['translator']) + '.\\par\n'
            'Logos Demos draft edition. Translation, OCR, and passage boundaries await editorial proofing.\\par\n'
            'Source repository: \\url{https://github.com/' + book['repo'] + '}.\\par\n'
            'Preserved source and normalization provenance: \\texttt{sources/}, \\texttt{corpus.json}.\\par\n'
            'Editorial review and translation attribution remain pending.\\par\n')
        if book['civilization'] == 'india':
            files['edition.tex'] += 'Brahmi is a modern transliteration of the Sanskrit source, not a facsimile of an ancient manuscript.\\par\n'
        if book['slug'] in ('ramayana','mahabharata'):
            files['edition.tex'] += 'Chapter and passage labels follow the ordered source edition; they are not newly assigned canonical verse numbers.\\par\n'
        if book['civilization'] == 'babylon':
            files['edition.tex'] += 'Cuneiform renders an identified manuscript alongside the composite Akkadian. Unreadable or unencoded signs use x; textual gaps remain visible.\\par\n'
        for name, content in files.items():
            if name in ('book.tex', 'edition.tex') or not (directory / name).exists():
                write(directory / name, content)
        readme(book)


def help_text(name='all'):
    print('Logos Demos: ' + ', '.join(b['title'] for b in books(name)))
    print('''
No default build. Text and infrastructure commands:
  make status / doctor / validate / test
  make fetch                 Restore registered sources into src/<repository>/
  make import                Normalize supported upstream formats; no TeX run
  make normalize             Regenerate from reviewed corpus.json
  make plan                  Print KDP paths and settings; no build
  make audit                 Verify current artifact evidence; no build

Explicit artifact builds (only run when requested):
  make gilgamesh / babylon / babylon-gilgamesh
  make gilgamesh-suite       All PDF/EPUB and print variants, including B&W
  make gilgamesh-bw / gilgamesh-ebook-bw / gilgamesh-kdp-bw
  make bhagavad-gita-cover
  make bhagavad-gita-kdp / bhagavad-gita-lulu
  make bhagavad-gita-kdp-hardcover / bhagavad-gita-lulu-hardcover
  make bhagavad-gita-kdp-paperback-original-7x10
  make bhagavad-gita-ebook / bhagavad-gita-ebook-release
  make bhagavad-gita-ebook-check

Inside a book directory use make pdf, cover, kdp, lulu, ebook, etc.
PRINT_PLAN=1 resolves print paths only. ALLOW_PARTIAL=1 permits a labeled
reading PDF/EPUB of an aligned fragment; print/release still requires a whole
work. Long works use balanced chapter-bounded print volumes. No uploads.
''')


def route(target):
    aliases = sorted({value for b in CATALOG for value in (b['id'], b['slug'], b['civilization'])}, key=len, reverse=True)
    for name in aliases:
        if target == name:
            return 'pdf', name
        if target.startswith(name + '-'):
            return target[len(name) + 1:], name
    raise ValueError('Unknown make target: ' + target)


def doctor(book):
    import subprocess
    requirements = ('git', 'lualatex', 'fc-match', 'pdfinfo', 'pdffonts', 'pdftocairo', 'qpdf', 'gs', 'epubcheck')
    result = {name: shutil.which(name) for name in requirements}
    for family in dict.fromkeys(('FreeSerif','Noto Serif Devanagari','DejaVu Sans',book['font'])):
        if family == book['font'] and book.get('font_path'):
            path = (HERE/book['id']/book['font_path']).resolve()
            if not path.is_file():raise ValueError('Missing bundled font: '+str(path))
            result['font:'+family] = str(path)
            if book['language'].startswith('zh'):
                # LuaTeX-ja uses the bundled static face; fontspec also resolves
                # the named CJK family for Latin punctuation in original runs.
                actual = subprocess.check_output(['fc-match','-f','%{family}',family],text=True)
                if family.casefold() not in actual.casefold():
                    raise ValueError('Required host CJK family is missing: '+family)
                result['font:host '+family]=actual
            continue
        if result['fc-match']:
            actual = subprocess.check_output(['fc-match', '-f', '%{family}', family], text=True)
            result['font:' + family] = actual
            if family.casefold() not in actual.casefold():
                raise ValueError(f'Required font {family!r} resolved to fallback {actual!r}')
    result['font:Latin Modern Roman (TeX)'] = subprocess.check_output(['kpsewhich', 'lmroman10-regular.otf'], text=True).strip()
    if not result['font:Latin Modern Roman (TeX)']:
        raise ValueError('Latin Modern Roman missing from the TeX distribution')
    print(json.dumps(result, indent=2))
    missing = [name for name in requirements if not result[name]]
    if missing:
        raise ValueError('Missing build tools: ' + ', '.join(missing))


def perform(action, book, args):
    directory = HERE / book['id']
    if action == 'status':
        print(json.dumps(status(book), ensure_ascii=False))
    elif action == 'fetch':
        with locked(directory):
            try:
                result = fetch_repositories(book)
            finally:
                readme(book)
        if result['status'] != 'cloned':
            raise ValueError(result['error'])
    elif action in ('import', 'normalize'):
        with locked(directory):
            corpus = read_json(Path(args.corpus)) if args.corpus else (acquire_local(book) if action == 'import' else read_json(directory / 'corpus.json', {}))
            if corpus.get('book') != book['id'] or corpus.get('schema') != 1:
                raise ValueError('corpus.json must have schema=1 and the matching book ID')
            export(book, corpus)
            readme(book)
        print(json.dumps(status(book), ensure_ascii=False))
    elif action == 'validate':
        corpus = read_json(directory / 'corpus.json', {})
        rows = validate(corpus)
        if corpus:
            check_generated(book)
        print(f"{book['id']}: {'structure valid' if corpus else 'pending import'}; {len(rows)} units; complete={corpus.get('complete', False)}")
    elif action == 'doctor':
        doctor(book)
    elif action == 'clean':
        # Keep source, normalized text, master.pdf and all publication artifacts.
        with locked(directory):
            shutil.rmtree(directory / 'build', ignore_errors=True)
    else:
        import publishing
        if action == 'plan' or (action.startswith(('kdp', 'lulu')) and args.plan):
            publishing.print_book(book, ('kdp' if action == 'plan' else action) + ('-bw' if args.monochrome else ''), plan_only=True)
            return
        with locked(directory):
            if action == 'pdf':
                publishing.pdf(book, args.allow_partial, args.monochrome)
            elif action == 'cover':
                publishing.cover(book, args.monochrome)
            elif action in ('ebook', 'ebook-release'):
                publishing.ebook(book, action == 'ebook-release', args.allow_partial, args.monochrome)
            elif action == 'ebook-check':
                publishing.check_epub(directory / 'ebook' / (book['slug'] + ('-bw' if args.monochrome else '') + '.epub'))
            elif action == 'plan' or action.startswith(('kdp', 'lulu')):
                publishing.print_book(book, ('kdp' if action == 'plan' else action) + ('-bw' if args.monochrome else ''),
                                      action == 'plan' or args.plan, args.allow_partial)
            elif action == 'suite':
                publishing.suite(book)
            else:
                raise ValueError('Unknown action: ' + action)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action', nargs='?', default='help')
    parser.add_argument('book', nargs='?', default='all')
    parser.add_argument('--plan', action='store_true')
    parser.add_argument('--allow-partial', action='store_true')
    parser.add_argument('--monochrome', action='store_true', help='Black text and rules; grayscale cover')
    parser.add_argument('--corpus', help='Reviewed schema=1 corpus to import; never infers alignment')
    args = parser.parse_args(argv)
    if args.action == 'scaffold':
        scaffold()
        return 0
    if args.action == 'route':
        args.action, args.book = route(args.book)
    if args.action == 'bw':
        args.action, args.monochrome = 'pdf', True
    elif args.action.endswith('-bw'):
        args.action, args.monochrome = args.action[:-3], True
    if args.action == 'help':
        help_text(args.book)
        return 0
    failed = False
    for book in books(args.book):
        try:
            perform(args.action, book, args)
        except (ValueError, OSError, KeyError, TypeError) as error:
            print(f"{book['id']}: {error}", file=sys.stderr)
            failed = True
        except Exception as error:
            # subprocess failures should identify the book and preserve the
            # command's own diagnostics, while allowing other books to proceed.
            import subprocess
            if not isinstance(error, subprocess.SubprocessError):
                raise
            print(f"{book['id']}: {error}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == '__main__':
    sys.exit(main())
