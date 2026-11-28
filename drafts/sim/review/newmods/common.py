import re, os
D='/tmp/claude-0/-home-user/7eb4ec94-764c-5989-af23-6a2e9e40b53c/scratchpad/dl'
VS='https://english.visitseoul.net'
HG='https://hangang.seoul.go.kr/www/contents/'
SRC={
 'namsanpark':VS+'/nature/NamsanPark/ENP003631',
 'namsangol':VS+'/attractions/Namsangol-Hanok-Village/ENP000276',
 'namdaemun':VS+'/shopping/Namdaemun-Market/ENP000085',
 'seoulforest':VS+'/nature/Seoul-Forest/ENP001838',
 'naksanwalk':VS+'/editorspicks/Seoul-City-Walking-Tour-Walking-around-Naksan-Park/ENN031917',
 'citywall':VS+'/attractions/Seoul-City-Wall/ENP000090',
 'historymus':VS+'/attractions/museumseoul/ENPmvjbam',
 'tongin':VS+'/restaurants/Tongin-Market/ENP000281',
 'seochonacc':VS+'/accessible-seoul/Seochon/ENN5l5vb5',
 'folk':VS+'/attractions/National-Folk-Museum-of-Korea/ENP001644',
 'childfolk':VS+'/attractions/Childrens-Folk-Museum/ENP005130',
 'cheonggye':VS+'/nature/CheonggyecheonStream/ENP000034',
 'gwhsq':VS+'/attractions/Gwanghwamun-Square/ENP001899',
 'gwhnight':VS+'/attractions/GwanghwamunSquareatNight/ENP016319',
 'hg_yeouido_go':HG+'671.do?mid=476',
 'hg_yeouido':HG+'669.do?mid=473',
 'cafelayered':VS+'/restaurants/Cafe-Layered-The-Hyundai-Seoul/ENP038027',
 'hyundai':VS+'/editorspicks/All-the-Desserts-You-Can-Imagine-The-Hyundai-Seoul-Food-Tour/ENN037990',
 'hg_rainbow':HG+'856.do?mid=849',
 'hg_banpo_go':HG+'665.do?mid=466',
 'rainbow':VS+'/attractions/Banpodaegyo-Bridge-Moonlight-Rainbow-Fountain/ENP002220',
 'ttukfountain':VS+'/entertainment/TtukseomMusicFountain/ENP9vyr4k',
 'hg_ttuk_go':HG+'656.do?mid=452',
 'hg_ttuk':HG+'654.do?mid=449',
 'hg_sled':HG+'757.do?mid=506',
 'mangwonmkt':VS+'/shopping/Mangwon-Market/ENP037950',
 'mangridan':VS+'/shopping/Mangridangil/ENP041785',
 'hg_mangwon_go':HG+'668.do?mid=471',
 'gyeongui':VS+'/nature/Gyeongui-Line-Forest-Park/ENP037160',
 'yeontral':VS+'/editorspicks/Yeontral-Park-A-New-Hot-Spot/ENN032114',
 'seoulsky':VS+'/attractions/SeoulSky/ENPowtoyc',
 'seokchon':VS+'/nature/Seokchon-Lake-Park/ENP001136',
 'starfield':VS+'/attractions/Starfield-Library/ENP026558',
 'bongeunsa':VS+'/attractions/Bongeunsa/ENP000411',
 'garosu':VS+'/editorspicks/A-Tour-of-Seoul’s-Streetside-Architecture-6-Garosu-gil/ENN039374',
 'leeum':VS+'/attractions/Leeum-Samsung-Museum-of-Art/ENP001232',
 'war':VS+'/attractions/WarMemorialofKorea/ENP000859',
 'kpophangang':VS+'/walking-tour/K-POP-HANGANG/ENN5h154u',
 'botanic':VS+'/nature/Seoul-Botanic-Park/ENP027397',
 'ansan':VS+'/nature/Ansan-Mountain/ENP037364',
 'ansancourse':VS+'/accessible-seoul/AnsanCourse/ENNjlyd7c',
 'sshbl':VS+'/entertainment/2024-sshbl/ENPnnbbgy',
 'ddp':VS+'/attractions/Dongdaemun-Design-Plaza-en/ENP024679',
 'novice':VS+'/mvp/4nights5dayscoursefornovices/ENN034896',
 'repeat':VS+'/mvp/3nights4dayscourseforthosewhohavevisitedSeoulalready/ENN034899',
}
FILE={k:(k if k.startswith('hg_') else 'p_'+k) for k in SRC}
CHK='2026-11-29'
def norm(s): return re.sub(r'\s+',' ',s.replace('​','')).strip()
_cache={}
def text(k):
    if k not in _cache: _cache[k]=norm(open(os.path.join(D,FILE[k]+'.txt'),encoding='utf-8').read())
    return _cache[k]
def F(text_ko, src, quote):
    """src: key in SRC, or 'content/en/x.md:N' (Nadri page)"""
    if src.startswith('content/'):
        return {'text_ko':text_ko,'source_url':None,'source_page':src,'quote':quote,'checked':CHK}
    return {'text_ko':text_ko,'source_url':SRC[src],'quote':quote,'checked':CHK}
def GS(src, quote): return {'url':SRC[src],'quote':quote}
def fit(**kw):
    out={}
    for p in ('solo','couple','friends','kids','seniors'):
        v=kw.get(p)
        out[p]={'value':v[0],'reason':v[1]} if v else {'value':None,'reason':None}
    return out
def check_quote(src_url=None, src_page=None, quote=''):
    q=norm(quote)
    if src_page:
        path,ln=src_page.rsplit(':',1)
        line=open('/home/user/gibyeol-board/'+path,encoding='utf-8').read().split('\n')[int(ln)-1]
        return q in norm(line)
    k=[k for k,v in SRC.items() if v==src_url][0]
    return q in text(k)
def M(id, name, area, area_display, cluster, tags, walk, slot, indoor, facts, getting_there, gt_src, gt_quote,
      fitv=None, first=(None,'근거 없음'), repeat=(None,'근거 없음'), story=None, story_src=None, story_quote=None,
      caution=None, caution_src=None, links=(), unverified=(), pair_with=(), **extra):
    m={'id':id,'name':dict(zip(('en','ko','ja','zh-tw'),name)),'area':area,'area_display':area_display,'cluster':cluster,'tags':list(tags)}
    if 'tag_note' in extra: m['tag_note']=extra.pop('tag_note')
    m['walk']=walk
    if 'walk_note' in extra: m['walk_note']=extra.pop('walk_note')
    m['slot']=list(slot)
    if 'slot_note' in extra: m['slot_note']=extra.pop('slot_note')
    m['indoor']=indoor
    m['fit']=fitv or fit()
    m['first_timer'],m['first_timer_basis']=first
    m['repeat_ok'],m['repeat_ok_basis']=repeat
    m['facts']=facts
    m['getting_there']=getting_there
    m['getting_there_source']=GS(gt_src,gt_quote) if gt_src else None
    m['story_ko']=story
    m['story_source']={'url':SRC[story_src],'quote':story_quote} if story_src else None
    m['caution_ko']=caution
    m['caution_source']=caution_src
    m['links']=list(links)
    m['unverified']=list(unverified)
    m['unverified_display']=list(unverified)
    if pair_with: m['pair_with']=list(pair_with)
    m.update(extra)
    return m
