"""The supplied eog.pdf, concorded to attested Akkadian/Sumerian passages.

Sandars is a prose synthesis, not a twelve-tablet translation. English order
therefore governs this edition. The eBL English and ETCSL English are internal
bridges, never substituted for the supplied translation in the reading text.
"""
from __future__ import annotations

import json
import math
import re
from pathlib import Path
import subprocess

from storage import data_exists, data_glob, read_text

from pipeline import HERE, clean, digest, read_json, write
from editorial import Embeddings, english_units, words, statistics_for

HEADINGS = ['GILGAMESH KING IN URUK','THE COMING OF ENKIDU','THE FOREST JOURNEY',
    'ISHTAR AND GILGAMESH, AND THE DEATH OF ENKIDU','THE SEARCH FOR EVERLASTING LIFE',
    'THE STORY OF THE FLOOD','THE RETURN','THE DEATH OF GILGAMESH','GLOSSARY OF NAMES']


def sections(text):
    # Locate the body after the contents, keeping page-continuation sentences.
    start = text.index('\f', text.index('GLOSSARY OF NAMES'))
    text = text[start:]
    positions=[]
    for title in HEADINGS:
        matches=list(re.finditer(r'^\s*'+re.escape(title)+r'\s*$',text,re.M))
        if len(matches)!=1:
            raise ValueError('Sandars: expected one body heading: '+title)
        positions.append(matches[0])
    result=[]
    for number in range(8):
        body=text[positions[number].end():positions[number+1].start()]
        # A following chapter numeral precedes its heading on a new PDF page.
        body=re.sub(r'\f\s*[1-7]\s*$', '', body)
        body=body.replace('\f','')
        body=re.sub(r'(?<=\w)-\n\s*(?=[a-z])','-',body)
        for before,after in [('the ranges through your land','he ranges through your land'),
                             ('Front the couch','From the couch'),
                             ('for die mother Ninhursag','for the mother Ninhursag')]:
            body=body.replace(before,after)
        paragraphs=[clean(p) for p in re.split(r'\n\s*\n',body) if clean(p)]
        result.append(dict(number=number,title=HEADINGS[number],text=clean(body),paragraphs=paragraphs))
    return result


def plain(parts):
    return ''.join(p.get('text',p.get('value','')) or plain(p.get('parts',[])) for p in parts)


def source_label(number):
    if number.get('type')=='LineNumberRange':
        return source_label(number['start'])+'–'+source_label(number['end'])
    return ((number.get('prefixModifier') or '')+str(number.get('number',number.get('value',number.get('type','gap'))))+
            ('′' if number.get('hasPrime') else '')+(number.get('suffixModifier') or ''))


def source_lines(base):
    data=read_json(base/'ebl-edition.json');signs=read_json(base/'cuneiform.json',{})
    result=[]
    for tablet in data['tablets']:
        for index,line in enumerate(tablet['lines'],1):
            result.append(dict(family='SB',tablet=tablet['number'],line=line['label'],ot=line['ot'],pivot=line['nt'],
                cuneiform=signs.get(f"{tablet['number']}.{index}",{}).get('text',''),
                witness=line.get('witness'),language='akk-Latn'))
    for path in data_glob(base, 'old-babylonian-*.json'):
        raw=read_json(path);name=path.stem.removeprefix('old-babylonian-')
        for line in raw['lines']:
            variant=next((v for v in line['variants'] if v['reconstruction']),None)
            tr=next((t for t in line.get('translation',[]) if t.get('language')=='en'),None)
            if not variant or not tr:
                continue
            ot=' '.join(t['value'] for t in variant['reconstruction'] if t['type'] not in
                        ('LanguageShift','MetricalFootSeparator','VerseSeparator'))
            number=line['number']
            label=source_label(number)
            result.append(dict(family='OB-'+name,tablet=name,line=label,ot=clean(ot),pivot=clean(plain(tr['parts'])),language='akk-Latn'))
    return result


def death_sources(base):
    from bs4 import BeautifulSoup
    original=BeautifulSoup(read_text(base/'etcsl-death-composite.html'),'html.parser')
    translation=BeautifulSoup(read_text(base/'etcsl-death-translation.html'),'html.parser')
    result=[]
    fragments=[]
    for paragraph in original.find_all('p'):
        contents=list(paragraph.contents)
        positions=[i for i,node in enumerate(contents) if getattr(node,'name',None)=='a' and
                   re.search(r'tr1813\.htm#para',node.get('href',''))]
        for n,start in enumerate(positions):
            end=positions[n+1] if n+1<len(positions) else len(contents)
            fragments.append(BeautifulSoup(''.join(str(node) for node in contents[start:end]),'html.parser'))
    for p in fragments:
        link=p.find('a',href=re.compile(r'tr1813\.htm#para'))
        ident=link['href'].split('#')[-1]
        translated=translation.find('a',attrs={'name':ident})
        if not translated:
            continue
        target=translated.find_parent('p')
        if not target:
            continue
        for anchor in target.find_all('a'):
            anchor.decompose()
        pivot=clean(target.get_text('',strip=False))
        for tag in p.select('sub'):
            tag.replace_with(tag.get_text().translate(str.maketrans('0123456789','₀₁₂₃₄₅₆₇₈₉')))
        # Superscript numbers after a line break are source line labels.
        for tag in p.find_all('sup'):
            if tag.get_text().isdigit():tag.replace_with(' ')
        for anchor in p.find_all('a'):
            anchor.decompose()
        ot=clean(p.get_text('',strip=False))
        if ot and pivot:
            result.append(dict(family='ETCSL-1.8.1.3',tablet='Death',line=ident,ot=ot,pivot=pivot,language='sux-Latn'))
    if len(result)<10:
        raise ValueError('ETCSL death extraction incomplete')
    return result


def candidates(lines, number):
    allowed={0:range(1,2),1:range(1,3),2:range(2,6),3:range(6,9),4:range(9,11),5:range(11,12),6:range(1,12)}[number]
    ob={0:(),1:('II',),2:('III',),3:('IM',),4:('VA-BM',),5:(),6:() }[number]
    output=[]
    for start,line in enumerate(lines):
        if not (line['family']=='SB' and line['tablet'] in allowed or line['family'].removeprefix('OB-') in ob):
            continue
        for size in range(1,6):
            group=lines[start:start+size]
            if len(group)!=size or any((r['family'],r['tablet'])!=(line['family'],line['tablet']) for r in group):
                break
            pivot=clean(' '.join(r['pivot'] for r in group if not r['pivot'].startswith('[English translation absent')))
            if not pivot:
                continue
            output.append(dict(start=start,end=start+size,family=line['family'],tablet=line['tablet'],
                ot=clean(' '.join(r['ot'] for r in group)),pivot=pivot,language=line['language'],
                references=[dict(family=r['family'],tablet=r['tablet'],line=r['line']) for r in group],
                cuneiform=clean(' '.join(r.get('cuneiform','') for r in group)),
                witnesses=[r['witness'] for r in group if r.get('witness')]))
    return output


def match(english, choices, cache, limits=None):
    import numpy as np
    a,b=cache.get(english),cache.get([c['pivot'] for c in choices])
    score=a@b.T
    lengths=np.array([words(c['pivot']) for c in choices])
    for i,text in enumerate(english):
        score[i]-=.08*np.abs(np.log((lengths+5)/(words(text)+5)))
        if limits and limits[i]:
            lower,upper=limits[i]
            for j,choice in enumerate(choices):
                labels=[int(m[0]) for ref in choice['references'] if (m:=re.match(r'\d+',ref.get('line','')))]
                if choice['family']!='SB' or not labels or min(labels)<lower or max(labels)>upper:
                    score[i,j]=-100.
    # Beam search favors adjacent source passages while allowing the deliberate
    # rearrangements and older-version insertions in Sandars's synthesis.
    beam=[(0.,None,[])]
    for i in range(len(english)):
        top=np.argsort(score[i])[-16:]
        next_beam=[]
        for index in top:
            choice=choices[index]
            best=None
            for previous,old,path in beam:
                penalty=0.
                if old is not None:
                    last=choices[old]
                    if last['family']!=choice['family']:
                        penalty=.10
                    elif choice['start']<last['start']-1:
                        penalty=.13+min(.12,.002*(last['start']-choice['start']))
                    else:
                        penalty=min(.10,.004*abs(choice['start']-last['end']))
                value=previous+float(score[i,index])-penalty
                if best is None or value>best[0]:best=(value,int(index),path+[int(index)])
            next_beam.append(best)
        beam=sorted(next_beam,reverse=True,key=lambda x:x[0])[:16]
    return [(choices[j],round(float(a[i]@b[j]),4)) for i,j in enumerate(beam[0][2])]


def acquire(book):
    base=HERE/book['id']/'sources'
    metadata=base/'sandars-extraction.json'
    pdf=base/'sandars-eog.pdf'
    if not data_exists(pdf):raise ValueError('Restore the supplied eog.pdf as sources/sandars-eog.pdf')
    extraction=read_json(metadata,{})
    if extraction.get('pdf_sha256')!=digest(pdf):
        text=subprocess.check_output(['pdftotext','-layout',str(pdf),'-'],text=True)
        if not text.strip():raise ValueError('The supplied Gilgamesh PDF has no extractable text')
        write(base/'sandars-eog.txt',text)
        write(metadata,dict(pdf_sha256=digest(pdf),text_sha256=digest(base/'sandars-eog.txt'),method='pdftotext -layout; no OCR'))
    inputs=[base/name for name in ('sandars-eog.pdf','sandars-eog.txt','ebl-edition.json','cuneiform.json',
        'etcsl-death-composite.html','etcsl-death-translation.html','sandars-extraction.json')]+data_glob(base, 'old-babylonian-*.json')
    if not all(data_exists(path) for path in inputs):
        raise ValueError('Sandars sources missing; restore the captured eog.pdf and concordance witnesses')
    cached=read_json(base/'sandars-concordance.json',{})
    if (cached.get('concordance_recipe_sha256')==digest(Path(__file__)) and
            cached.get('sources')==[dict(path=str(p.relative_to(base.parent)),sha256=digest(p)) for p in inputs]):
        return cached
    chapters=sections(read_text(base/'sandars-eog.txt'))
    lines=source_lines(base);death=death_sources(base)
    plans=[]
    for chapter in chapters:
        english=[];limits=[]
        for index,paragraph in enumerate(chapter['paragraphs']):
            units=english_units(paragraph);english+=units
            limit=([(1,10),(48,85),(11,24)][index] if chapter['number']==0 and index<3 else None)
            limits.extend([limit]*len(units))
        choices=(candidates(lines,chapter['number']) if chapter['number']<7 else
            [dict(row,start=i,end=i+1,references=[dict(family=row['family'],section=row['line'])]) for i,row in enumerate(death)])
        plans.append((chapter,english,choices,limits))
    records=[];cache=Embeddings()
    try:
        cache.prepare([text for _,eng,choices,_ in plans for text in eng+[c['pivot'] for c in choices]])
        for chapter,english,choices,limits in plans:
            print('Concording Sandars',chapter['title'],len(english),'passages',flush=True)
            matched=match(english,choices,cache,limits)
            if chapter['number']==7:
                # Source-led review of the short death chapter: the memorial,
                # destiny, lament and offering passages have explicit ETCSL
                # counterparts. Sandars rearranges them, defeating sequence
                # penalties and generic nearest-neighbor matching.
                mapping=[8,8,8,9,9,9,1,1,1,2,2,16,17,17,17,17,17,18,19]
                if len(english)!=len(mapping):raise ValueError('Review Sandars death-chapter anchors after segmentation changes')
                by_id={c['line']:c for c in choices}
                matched=[(by_id['para'+str(ref)],round(float(cache.get([text])[0]@cache.get([by_id['para'+str(ref)]['pivot']])[0]),4))
                         for text,ref in zip(english,mapping)]
            for number,(nt,(original,score)) in enumerate(zip(english,matched),1):
                row=dict(division='01-gilgamesh',chapter=f"{chapter['number']:02}",unit=str(number),
                    ot=original['ot'],nt=nt,language=original['language'],
                    source_references=original['references'],alignment='sandars-composite-to-attested-source-window; semantic-draft',
                    alignment_score=score,boundary_review=True)
                if chapter['number']==7:row['alignment']='editorially-reviewed-Sandars-to-ETCSL-passage-context; draft-boundaries'
                if original.get('cuneiform'):
                    row['cuneiform']=''.join('x' if 0xF0000<=ord(c)<=0x10ffff else c for c in original['cuneiform'])
                    row['cuneiform_witnesses']=original.get('witnesses',[])
                records.append(row)
    finally:
        cache.close()
    for chapter in chapters:
        actual=''.join(r['nt'] for r in records if r['chapter']==f"{chapter['number']:02}")
        if re.sub(r'\s+','',actual)!=re.sub(r'\s+','',chapter['text']):
            raise ValueError('Sandars text lost while concording a chapter')
    return dict(schema=1,book=book['id'],complete=True,records=records,
        concordance_recipe_sha256=digest(Path(__file__)),
        sources=[dict(path=str(p.relative_to(base.parent)),sha256=digest(p)) for p in inputs],
        note='English is the supplied eog.pdf (N. K. Sandars; its title page misspells the surname Sanders): prologue and all seven narrative chapters. The glossary is retained in the captured PDF, outside the bilingual narrative. Sandars combines and rearranges versions. Original-language windows come from eBL Standard/Old Babylonian and ETCSL 1.8.1.3 (Sumerian death poem), identified per passage. This is a draft semantic concordance, not a line-for-line translation or complete Standard Babylonian edition; source windows may overlap or repeat. The earlier twelve-tablet source captures remain available.',
        chapter_titles={f"{c['number']:02}":c['title'].title() for c in chapters},
        english_source=dict(path='sources/sandars-eog.pdf',sha256=digest(base/'sandars-eog.pdf')),
        editorial=dict(recipe='sandars-concordance-2026-10-27-v1',after=statistics_for(records),
            conservation='Complete normalized English character stream verified separately in all eight sections, after three explicit capture typo repairs and line-end hyphen joins.',
            corrections=[dict(before='the ranges through your land',after='he ranges through your land'),
                         dict(before='Front the couch',after='From the couch'),
                         dict(before='for die mother Ninhursag',after='for the mother Ninhursag')]))
